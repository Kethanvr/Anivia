#!/usr/bin/env python3
"""Create a transparent text-quality review package without rewriting input files.

This script extracts readable text from LaTeX or PDF files, runs the local
ai-text-detector when available, and reports repeated or vague wording for
manual review. It never edits the input file or automatically rewrites text.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path
from typing import Any


VAGUE_PATTERNS = (
    r"\badvanced\b",
    r"\binnovative\b",
    r"\bhigh[- ]precision\b",
    r"\bintelligent\b",
    r"\bseamless\b",
    r"\bstate[- ]of[- ]the[- ]art\b",
    r"\bvarious\b",
    r"\betc\.?\b",
    r"\bmay\s+(?:be|provide|allow|enable)\b",
    r"\bconfigured to\b",
    r"\boptimized for\b",
)


def strip_tex(text: str) -> str:
    """Extract an approximate readable copy from a LaTeX source file."""
    text = re.sub(r"(?m)^\s*%.*$", "", text)
    text = re.sub(r"\\begin\{document\}|\\end\{document\}", "\n", text)
    text = re.sub(r"\\(?:begin|end)\{[^}]*\}", "", text)
    text = re.sub(r"\\(documentclass|usepackage|usetikzlibrary)\s*(?:\[[^]]*\])?\s*\{[^}]*\}", "", text)
    text = re.sub(r"\\includepdf\s*(?:\[[^]]*\])?\s*\{[^}]*\}", "", text)
    text = re.sub(r"\\href\{[^}]*\}\{([^}]*)\}", r"\1", text)
    text = re.sub(r"\\textbf\{([^{}]*)\}|\\textit\{([^{}]*)\}|\\emph\{([^{}]*)\}", lambda m: next(group for group in m.groups() if group is not None), text)
    text = re.sub(r"\\(section|subsection|subsubsection|specheading)\{([^{}]*)\}", r"\2\n", text)
    text = re.sub(r"\\[a-zA-Z]+(?:\s*\[[^]]*\])?", "", text)
    text = re.sub(r"[{}]", "", text)
    text = text.replace("\\\\", "\n").replace("~", " ")
    text = re.sub(r"(?m)^\s*[-*]\s*", "", text)
    return normalize_text(text)


def extract_text(path: Path) -> str:
    if path.suffix.lower() == ".pdf":
        try:
            completed = subprocess.run(
                ["pdftotext", "-layout", str(path), "-"],
                check=True,
                capture_output=True,
                text=True,
            )
        except FileNotFoundError as exc:
            raise RuntimeError("pdftotext is required for PDF input") from exc
        return normalize_text(completed.stdout)
    raw = path.read_text(encoding="utf-8")
    return strip_tex(raw) if path.suffix.lower() == ".tex" else normalize_text(raw)


def extract_content_only(path: Path) -> str:
    """Extract substantive prose from a LaTeX source, excluding front matter and figures."""
    if path.suffix.lower() != ".tex":
        raise ValueError("--content-only currently supports .tex input only")
    raw = path.read_text(encoding="utf-8")
    if "\\begin{document}" in raw:
        raw = raw.split("\\begin{document}", 1)[1]
    if "\\end{document}" in raw:
        raw = raw.rsplit("\\end{document}", 1)[0]
    raw = re.sub(r"(?s)\\begin\{center\}.*?\\end\{center\}", "", raw)
    raw = re.sub(r"(?s)\\specheading\{1\. TITLE OF THE INVENTION\}.*?(?=\\specheading\{FIELD OF INVENTION\})", "", raw)
    raw = re.sub(r"(?s)\\specheading\{2\. APPLICANT\(S\)\}.*?(?=\\specheading\{FIELD OF INVENTION\})", "", raw)
    raw = re.sub(r"(?s)\\specheading\{3\. PREAMBLE TO THE DESCRIPTION\}.*?(?=\\specheading\{FIELD OF INVENTION\})", "", raw)
    raw = re.sub(r"(?s)\\textbf\{1\. TITLE OF THE INVENTION\}.*?(?=\\textbf\{2\. ABSTRACT OF THE INVENTION\})", "", raw)
    raw = re.sub(r"(?s)\\specheading\{TECHNICAL FIGURES\}.*?\\clearpage", "", raw)
    raw = re.sub(r"(?s)\\includepdf\s*(?:\[[^]]*\])?\s*\{[^}]*\}", "", raw)
    return strip_tex(raw)


def normalize_text(text: str) -> str:
    text = text.replace("\u00a0", " ")
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def sentences(text: str) -> list[str]:
    return [
        sentence.strip()
        for sentence in re.split(r"(?<=[.!?])\s+|\n+", text)
        if len(sentence.strip()) >= 35
    ]


def review_flags(text: str) -> dict[str, Any]:
    sentence_list = sentences(text)
    normalized_sentences = [re.sub(r"[^a-z0-9 ]", "", s.lower()) for s in sentence_list]
    sentence_counts = Counter(normalized_sentences)
    repeated_sentences = [
        {"count": count, "text": sentence_list[index]}
        for normalized, count in sentence_counts.items()
        if count > 1
        for index, candidate in enumerate(normalized_sentences)
        if candidate == normalized
    ]

    words = re.findall(r"[A-Za-z][A-Za-z'-]*", text.lower())
    ngrams = Counter(" ".join(words[index:index + 4]) for index in range(max(0, len(words) - 3)))
    repeated_phrases = [
        {"count": count, "phrase": phrase}
        for phrase, count in ngrams.most_common()
        if count >= 3 and len(set(phrase.split())) >= 3
    ][:20]

    vague_terms = []
    for pattern in VAGUE_PATTERNS:
        matches = re.findall(pattern, text, flags=re.IGNORECASE)
        if matches:
            vague_terms.append({"pattern": pattern, "count": len(matches)})

    return {
        "sentence_count": len(sentence_list),
        "repeated_sentences": repeated_sentences,
        "repeated_four_word_phrases": repeated_phrases,
        "vague_or_promotional_terms": vague_terms,
        "manual_review_note": "These are review prompts, not automatic corrections or authorship conclusions.",
    }


def run_detector(text_path: Path, detector_root: Path) -> dict[str, Any]:
    cli = detector_root / "src" / "aidetect" / "cli.py"
    if not cli.exists():
        return {"status": "unavailable", "reason": f"Detector not found at {detector_root}"}
    environment = os.environ.copy()
    source_path = str(detector_root / "src")
    environment["PYTHONPATH"] = source_path + os.pathsep + environment.get("PYTHONPATH", "")
    completed = subprocess.run(
        [sys.executable, "-m", "aidetect.cli", str(text_path), "--json"],
        cwd=detector_root,
        env=environment,
        capture_output=True,
        text=True,
    )
    if completed.returncode != 0:
        return {"status": "error", "returncode": completed.returncode, "stderr": completed.stderr.strip()}
    result = json.loads(completed.stdout)
    result["status"] = "ok"
    return result


def write_review_copy(path: Path, source: Path, text: str, flags: dict[str, Any]) -> None:
    lines = [
        f"READ-ONLY REVIEW COPY: {source}",
        "This file is an extracted text view. It is not a replacement for the source and was not automatically rewritten.",
        "",
        text,
        "",
        "--- MANUAL REVIEW FLAGS ---",
        json.dumps(flags, ensure_ascii=False, indent=2),
    ]
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def write_content_markdown(path: Path, source: Path, text: str) -> int:
    word_count = len(re.findall(r"[A-Za-z][A-Za-z'-]*", text))
    path.write_text(text.rstrip() + "\n", encoding="utf-8")
    return word_count


def write_markdown(path: Path, source: Path, detector: dict[str, Any], flags: dict[str, Any]) -> None:
    lines = [f"# Text review: `{source.name}`", "", "This report is a review aid. It is not an authorship determination.", ""]
    if detector.get("status") == "ok":
        lines += [
            "## Detector result",
            "",
            f"- Score: **{detector['score']}/100**",
            f"- Verdict: **{detector['verdict']}**",
            f"- Confidence: **{detector['confidence']}**",
            f"- Words analyzed: **{detector['word_count']}**",
            "",
        ]
        lines.append(f"Conclusion: {detector['conclusion']}")
    else:
        lines += ["## Detector result", "", f"- Status: `{detector.get('status')}`", f"- Reason: {detector.get('reason', detector.get('stderr', 'unknown'))}"]
    lines += [
        "",
        "## Manual review flags",
        "",
        f"- Sentences reviewed: {flags['sentence_count']}",
        f"- Repeated sentences: {len(flags['repeated_sentences'])}",
        f"- Repeated four-word phrases: {len(flags['repeated_four_word_phrases'])}",
        f"- Vague/promotional term patterns: {len(flags['vague_or_promotional_terms'])}",
        "",
        "Review the source before changing any wording, especially claims, technical distinctions, prior-art descriptions, and component specifications.",
    ]
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="+", type=Path, help=".tex, .pdf, or plain-text files")
    parser.add_argument("--output-dir", type=Path, default=Path("text_review"), help="Directory for reports and review copies")
    parser.add_argument("--detector-root", type=Path, default=Path("ai-text-detector"), help="Cloned ai-text-detector repository")
    parser.add_argument("--content-only", action="store_true", help="Also create a Markdown copy containing substantive .tex prose and its word count")
    parser.add_argument("--combined-content-output", type=Path, help="Write all content-only text into one pure-text Markdown file")
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)

    combined_content: list[str] = []
    for source in args.files:
        source = source.resolve()
        text = extract_text(source)
        extracted_path = args.output_dir / f"{source.stem}.extracted.txt"
        extracted_path.write_text(text + "\n", encoding="utf-8")
        flags = review_flags(text)
        detector = run_detector(extracted_path, args.detector_root.resolve())
        report = {"source": str(source), "detector": detector, "manual_review": flags}
        (args.output_dir / f"{source.stem}.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        write_markdown(args.output_dir / f"{source.stem}.md", source, detector, flags)
        write_review_copy(args.output_dir / f"{source.stem}.review.txt", source, text, flags)
        if args.content_only:
            content_text = extract_content_only(source)
            content_words = write_content_markdown(args.output_dir / f"{source.stem}.content.md", source, content_text)
            combined_content.append(content_text)
            print(f"{source.name}: content-only words={content_words}")
        print(f"{source.name}: {detector.get('verdict', detector.get('status'))} ({detector.get('score', 'n/a')}/100)")
    if args.combined_content_output:
        if not args.content_only:
            parser.error("--combined-content-output requires --content-only")
        args.combined_content_output.parent.mkdir(parents=True, exist_ok=True)
        args.combined_content_output.write_text("\n\n".join(combined_content).rstrip() + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

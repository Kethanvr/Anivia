# Editable LaTeX Layouts Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** Rebuild the three LaTeX sources so their PDFs visually match the supplied Word/PDF documents while keeping the content editable.

**Architecture:** Use one self-contained LaTeX source per document. Shared typography and page geometry will be declared in each source so every file compiles independently. Structured content will use headings, paragraphs, lists, and multi-page tables rather than verbatim text.

**Tech Stack:** pdfLaTeX, `geometry`, `array`, `tabularx`, `longtable`, `enumitem`, and `hyperref` where links are present.

**Spec:** The approved editable-LaTeX design in the conversation.

## Global Constraints

- Preserve the original wording and source documents.
- Keep the three `.tex` files and generated PDFs at the project root.
- Keep source Word/PDF files in `docs/` and build artifacts/logs in `latex_build/`.
- Do not introduce external data, secrets, or unrelated files.

## Review Focus

- Headings and title blocks must remain visually distinct and aligned like the originals.
- Long prose must wrap naturally instead of being clipped or monospaced.
- Inventor and novelty tables must fit the page and continue across pages where needed.
- URLs and punctuation must compile with the locally available pdfLaTeX.
- Rendered PDFs must be opened and compared with the original reference renders.

### Task 1: Rebuild the inventor privilege application

- Replace verbatim content with styled paragraphs, bold subject/title text, a rule, and the four-row inventor table.
- Compile the document and confirm the table and page layout render without overfull/clipped content.

### Task 2: Rebuild the corrected patent specification

- Convert the extracted source into headings, paragraphs, numbered objectives, and bullet points.
- Compile and inspect the first and final pages for layout fidelity.

### Task 3: Rebuild the original patent specification

- Convert the abstract and comparative novelty section into editable prose and a multi-page `longtable`.
- Compile and inspect the table across page breaks.

### Task 4: Final verification

- Compile all three files with pdfLaTeX.
- Run `pdfinfo` and `pdftotext` sanity checks.
- Render representative pages and compare them with the original documents.
- Keep all auxiliary output under `latex_build/`.

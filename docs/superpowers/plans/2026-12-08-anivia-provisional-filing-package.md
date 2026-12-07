# ANIVIA Provisional Filing Package Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** Convert the ANIVIA main specification into a clearly labelled provisional draft and add an official Indian filing checklist without changing the existing three-file root layout.

**Architecture:** The existing main LaTeX specification remains the single source for the provisional technical disclosure. The inventor privilege letter and prior-art comparison remain separate supporting documents. A Markdown checklist records filing requirements and official IP India links without inventing applicant or fee data.

**Tech Stack:** LaTeX, `pdflatex`, PDF text extraction/rendering, Markdown, Git.

**Spec:** `docs/superpowers/specs/2026-12-08-anivia-provisional-filing-design.md`

## Global Constraints

- Keep the three `.tex` and generated `.pdf` files at the repository root.
- Do not modify or overwrite original files under `docs/` except by adding the filing checklist path.
- Use official IP India links for legal/form references.
- Do not claim the product is built or tested.
- Do not claim patentability or grant status.
- Do not invent applicant, inventor, fee, or filing-date values.

## Review Focus

- Provisional versus complete wording: verify the preamble and claim-section labels do not present the draft as a complete filed specification.
- Technical disclosure: verify the provisional still includes the battery-state, event-record, Pet Passport, and recommendation mechanisms.
- Rule traceability: verify every checklist item links to an official IP India page where applicable.
- PDF integrity: verify title, diagrams, page flow, and absence of LaTeX warnings.
- Filing placeholders: verify missing legal/account details are explicitly marked for manual completion.

### Task 1: Convert the main specification to provisional wording

**Files:**
- Modify: `01_patent_specification_corrected.tex`
- Generate: `01_patent_specification_corrected.pdf`

- [x] Change the Form 2 preamble to provisional wording.
- [x] Rename the formal claims heading to draft protection themes and add a clear note that formal claims will be finalized in the complete specification.
- [x] Preserve the technical disclosure, figures, title, and reference numerals.

### Task 2: Add the Indian filing checklist

**Files:**
- Create: `docs/filing/ANIVIA_PROVISIONAL_FILING_CHECKLIST.md`

- [x] List Form 1, Form 2, abstract, drawings, Form 3, Form 5, Form 26 when applicable, fee, signature, and filing receipt.
- [x] Explain the 12-month complete-specification follow-up.
- [x] Include official IP India links and manual placeholders.

### Task 3: Rebuild and inspect all PDFs

**Files:**
- Modify: `01_patent_specification_corrected.pdf`, `02_inventor_privilege_application.pdf`, `03_patent_specification_original_pdf.pdf`
- Modify: `latex_build/` logs and auxiliary files

- [x] Compile all root `.tex` files into `latex_build/`.
- [x] Extract text and verify provisional wording, title, technical sections, and prior-art entries.
- [x] Render representative pages and inspect for clipping, table overflow, and figure readability.
- [x] Run `git diff --check` and confirm no LaTeX warnings.

### Task 4: Review, commit, and draft PR

**Files:**
- Review all changed files.

- [ ] Inspect the diff for unsupported claims, secrets, accidental edits, and generated-file drift.
- [ ] Run the pre-PR review and simplification checks.
- [ ] Commit in first-person voice.
- [ ] Push the feature branch and open a draft PR; do not push directly to `main`.

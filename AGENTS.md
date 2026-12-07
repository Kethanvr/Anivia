# ANIVIA repository instructions

## Purpose

This repository stores the ANIVIA patent and inventor-privilege documents, their editable LaTeX sources, generated PDFs, original Word/PDF source files, and build logs.

## Repository layout

- The three `.tex` files and generated `.pdf` files stay at the repository root.
- Original Word and PDF documents stay under `docs/`.
- LaTeX auxiliary files, compiler logs, and plans stay under `latex_build/`.
- Do not delete or overwrite original files in `docs/` when editing LaTeX sources.

## Patent and prior-art reference

- Always consult `03_patent_specification_original_pdf.tex` when discussing ANIVIA novelty, prior art, or patent differences.
- Its comparative novelty table lists the researched patent IDs, Indian sources, commercial references, and links, including CA3121938C, CA2916355A1, US11564572B2, WO2019132803A2, US10045511B1, US8816864B2, US20200359605A1, JP7578805B2, US7411492B2, US9615547B2, US20210125152A1, PetHub, IN202411070545A, KSCST 49S BE 0391, and IN202411000987A.
- Do not describe a feature as novel without checking that comparison and distinguishing the exact technical mechanism.
- Treat patentability and infringement conclusions as requiring qualified patent counsel; document-based analysis is not legal advice.

## LaTeX workflow

- Use local `pdflatex` for normal builds.
- Compile each root source with output directed to `latex_build/`, then move only the resulting PDF to the repository root:

  ```bash
  for f in *.tex; do
    pdflatex -interaction=nonstopmode -halt-on-error \
      -output-directory latex_build "$f"
  done
  mv latex_build/*.pdf .
  ```

- Inspect rendered PDFs for clipped text, table overflow, incorrect page breaks, and formatting drift before pushing.
- Keep generated auxiliary files and logs out of the repository root.

## Change and push workflow

- After every repository change, inspect the diff and run the relevant verification.
- Commit every completed change with a focused commit message.
- This repository does not use pull requests. Do not open or request a pull request for repository changes.
- Make changes on a feature branch/worktree, commit and push the feature branch when useful, then merge the completed branch locally into `main` after verification.
- Push the locally merged `main` branch to `origin/main` after verification.
- Do not leave completed repository changes uncommitted or unpushed.
- Preserve unrelated user changes and never expose secrets or credentials.

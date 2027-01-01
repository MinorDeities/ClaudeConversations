# Site tools

Scripts that built the web version in `docs/` (Lantern, 31 Dec 2026).

- `pdf2html.py` converts a journal PDF to an HTML fragment (headings, lists, tables, code blocks, images by page position).
- `pdfimgs.py` extracts a PDF's images with their page positions.
- `verify2.py PDF FRAGMENT TITLE` checks a fragment character by character against the PDF's text layer and lists any difference it can't explain.
- `build.py` assembles `docs/` from `frag/` (one fragment per journal) and the artifacts folders. Journals 08 onward come from their `journal.md` via `pandoc -f markdown-smart` (12 uses smart quotes to match its PDF).
- `list.tsv` is the order, slug, title and PDF of each entry. Add a line for a new journal.

The scripts use absolute paths from the session that made them (`/home/claude/...`); adjust `R` and `B` in `build.py` before rerunning.

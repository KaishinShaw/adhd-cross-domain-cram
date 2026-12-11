# Corpus Triage and Zero-Dependency Extraction Protocol

## Forensic Audit Before Extraction

Run `python3 .agents/skills/adhd-cross-domain-cram/scripts/inspect_materials.py .` from the workspace root first to inspect all files without modifying disk state. Rank materials by empirical exam relevance rather than file size or user intuition:

1. **Recent exams matching the exact course and instructor (Tier 1).** Verify dates inside the document body, not just filenames. Separate current-format exams from decade-old undergraduate or elective exams.
2. **Current-year syllabus-aligned study guides (Tier 1).** Check PDF creation dates, chapter counts against the official syllabus, and whether the author encoded exam weight via font color or bold styles.
3. **High-density curated Q&A and mnemonic banks (Tier 2).** Prioritize text-rich `.docx` files containing frequency counts, short-answer checklists, and memory hooks.
4. **Current-year lecture slides and worked calculation packs (Tier 3).** Use these to verify formulas, newly added chapters, and diagram logic.
5. **Screenshot-heavy personal notes and legacy exams (Tier 4).** A 23 MB `.docx` with 106 embedded images and only 14,000 text characters carries lower retrieval density per minute than a 47,000-character structured guide. Archive for reference rather than primary reading.
6. **Quarantined noise (Skip).** Plagiarism check HTML dumps, previous students' term papers, temporary lock files (`~WRL*.tmp`), `__MACOSX/`, and multi-hundred-page statistical yearbooks dilute both human focus and AI retrieval. Record skipped entries in `extracted/SKIPPED_NOISE.txt`.

## Zero-Dependency Technical Patterns

When Python package managers (`pip`, `uv`) are absent or time is scarce, rely on standard library modules plus common Linux/macOS binaries:

### 1. Zip Encoding Recovery (Chinese / CJK Archives)

Archives created on Windows often omit the UTF-8 flag (`0x800`) and encode filenames in `gb18030` or `cp936`. Always decode entry names in Python rather than calling raw `unzip`:

```python
def decode_zip_name(info):
    if info.flag_bits & 0x800:
        return info.filename
    try:
        return info.filename.encode("cp437").decode("gb18030")
    except (UnicodeEncodeError, UnicodeDecodeError):
        return info.filename
```

### 2. Lossless PDF Font-Color Extraction

Plain `pdftotext` strips color coding. When a study guide marks question types by text color (for example, red definitions, blue essay points, green calculation frameworks), run `pdftohtml -i -xml -stdout "<file.pdf>"` (the `-i` flag prevents dumping image files into the working directory). Parse `<fontspec id="..." color="#hex"/>` and map each `<text font="...">` span to explicit semantic tags in the generated Markdown.

### 3. Legacy `.doc` Conversion

Legacy binary `.doc` files cannot be read via `zipfile`. Batch-convert them cleanly using LibreOffice in headless mode:

```bash
libreoffice --headless --convert-to docx --outdir extracted/converted_docx path/to/file.doc
```

Then extract paragraph and table text from `word/document.xml` using Python's built-in `zipfile` and `xml.etree.ElementTree`.

### 4. NotebookLM Audio Pack Hygiene

Assemble `notebooklm_pack/` with 8 to 12 cleanly named files (numbered `01_` through `12_`) strictly from Tiers 1 to 3. Avoid uploading duplicate versions, raw 500-file archives, or screenshot-only decks so NotebookLM's citation index and Audio Overview podcast stay anchored to high-yield exam content.

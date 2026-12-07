"""Reads uploaded reference files into plain text. No Streamlit code here."""

import io

ALLOWED = ["pdf", "txt", "md", "csv", "json"]
MAX_FILES = 5
MAX_CHARS_PER_FILE = 15000
MAX_CHARS_TOTAL = 40000
MAX_PDF_PAGES = 40


def _pdf_text(data: bytes) -> str:
    from pypdf import PdfReader  # imported here so other file types work without it

    reader = PdfReader(io.BytesIO(data))
    return "\n".join((page.extract_text() or "") for page in reader.pages[:MAX_PDF_PAGES])


def read_files(files) -> dict:
    """
    Returns {"text": str, "names": [files used], "warnings": [messages]}.
    The text is cut to a fixed size so one large file cannot overload the prompt.
    """
    names, parts, warnings = [], [], []
    files = list(files or [])
    total = 0

    if len(files) > MAX_FILES:
        warnings.append(f"Only the first {MAX_FILES} files are used. The others were ignored.")

    for uploaded in files[:MAX_FILES]:
        name = uploaded.name
        extension = name.rsplit(".", 1)[-1].lower() if "." in name else ""

        try:
            data = uploaded.getvalue()
            if extension == "pdf":
                text = _pdf_text(data)
            else:
                text = data.decode("utf-8", errors="replace")
        except ImportError:
            warnings.append(f"{name} was skipped. PDF support needs the pypdf package (pip install pypdf).")
            continue
        except Exception as e:
            warnings.append(f"{name} could not be read ({type(e).__name__}).")
            continue

        text = text.strip()
        if not text:
            warnings.append(f"{name} has no readable text and was skipped (scanned PDFs have none).")
            continue

        room = MAX_CHARS_TOTAL - total
        if room <= 0:
            warnings.append(f"{name} was skipped because the size limit for documents was reached.")
            continue

        limit = min(MAX_CHARS_PER_FILE, room)
        if len(text) > limit:
            text = text[:limit]
            warnings.append(f"{name} was long, so only its first {limit:,} characters are used.")

        total += len(text)
        names.append(name)
        parts.append(f"--- File: {name} ---\n{text}")

    return {"text": "\n\n".join(parts), "names": names, "warnings": warnings}
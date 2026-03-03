

def extract_text_from_pdf(file):
    try:
        import PyPDF2
    except ImportError as e:
        raise ImportError(
            "PyPDF2 is required to extract text from PDF files. "
            "Install it with `pip install PyPDF2` and restart the app."
        ) from e

    reader = PyPDF2.PdfReader(file)
    text = []

    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text.append(page_text)

    return " ".join(text)


def extract_text_from_txt(file):
    return file.read().decode("utf-8", errors="ignore")

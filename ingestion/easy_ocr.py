import io


def extract_with_easyocr(file):
    try:
        import easyocr
        import numpy as np
        from pdf2image import convert_from_bytes
    except ImportError as e:
        raise ImportError(
            "easyocr, numpy and pdf2image are required for OCR. "
            "Install them with `pip install easyocr numpy pdf2image` and restart the app."
        ) from e

    reader = easyocr.Reader(['en'], gpu=False)
    pdf_bytes = io.BytesIO(file.read())
    images = convert_from_bytes(pdf_bytes.read())

    text_parts = []

    for img in images:
        result = reader.readtext(np.array(img))
        text_parts.append(" ".join([res[1] for res in result]))

    return " ".join(text_parts)

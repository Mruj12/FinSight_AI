from PIL import Image
import pytesseract


def extract_text(uploaded_file):
    """
    Extract text from an uploaded image file (Streamlit UploadedFile object).
    """
    image = Image.open(uploaded_file)
    image = image.convert("L")  # grayscale improves OCR accuracy
    text = pytesseract.image_to_string(image)
    return text.strip() if text.strip() else "No text found in image."
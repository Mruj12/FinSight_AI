import easyocr
import numpy as np
from PIL import Image


reader = easyocr.Reader(['en'])


def extract_text(image):

    # Convert Streamlit uploaded file to image
    img = Image.open(image)

    # Convert PIL image to numpy array
    img_array = np.array(img)

    # OCR
    result = reader.readtext(img_array)

    text = ""

    for item in result:
        text += item[1] + "\n"

    return text
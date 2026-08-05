import pandas as pd
from pypdf import PdfReader


# ---------- Read CSV ---------- #
def load_csv(file):

    df = pd.read_csv(file)

    return df


# ---------- Read PDF ---------- #
def load_pdf(file):

    reader = PdfReader(file)

    text = ""

    for page in reader.pages:
        text += page.extract_text() + "\n"

    return text
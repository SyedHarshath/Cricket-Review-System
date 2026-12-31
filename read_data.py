from pypdf import PdfReader
from pathlib import Path
import re

def read_pdf_data(dataset_path: Path):

    reader = PdfReader(dataset_path)
    return reader
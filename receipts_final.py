
pip install pdfplumber

import pdfplumber
import pandas as pd
import os

pdf_path = "/content/****.pdf" #Replace with your own path
 
with pdfplumber.open(pdf_path) as pdf:
    # Extract text from page 1 and page 2
    text1 = pdf.pages[0].extract_text()
    text2 = pdf.pages[1].extract_text()

# Combine text from both pages
combined_text = text1 + "\n" + text2

# Split text into lines
text_list = combined_text.split("\n")

text_list

df = pd.DataFrame(text_list)

df.to_excel("processed_receipt.xlsx")
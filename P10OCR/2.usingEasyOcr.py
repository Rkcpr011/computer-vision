#  pip install easyocr

import easyocr

# Create reader (English)
reader = easyocr.Reader(['en'])

# Read text
results = reader.readtext('invoice.pdf')

# Print results
for (bbox, text, confidence) in results:
    print("Text:", text)
    print("Confidence:", confidence)
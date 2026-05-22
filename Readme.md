# PDF and Excel Text Extraction Utility

This Python project extracts text content from PDF and Excel files and saves the extracted data into `.txt` files.

## Features

* Extracts text from PDF files using `PyPDF2`
* Extracts data from Excel (`.xlsx`) files using `pandas`
* Processes files from ZIP folders
* Automatically generates text output files
* Explored OCR support for scanned/image-based PDFs

## Technologies Used

* Python
* PyPDF2
* pandas
* openpyxl
* zipfile

## Installation

Install required libraries:

```bash
py -m pip install PyPDF2 pandas openpyxl
```

## Project Structure

```text
extract.py
Task1.zip
Task2.zip
```

## How to Run

```bash
py extract.py
```

## Output

The script generates:

* Extracted folders
* `.txt` files containing extracted text

## Notes

* Current implementation supports text-based PDFs.
* OCR can be integrated for scanned/image-based PDFs using `pytesseract`.

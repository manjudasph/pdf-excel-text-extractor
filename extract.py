import zipfile
import os
import PyPDF2
import pandas as pd

# Exact ZIP file names
zip_files = [
    "Task1 -20260522T080705Z-3-001.zip",
    "Task 2-20260522T080943Z-3-001.zip"
]

# Process each ZIP
for zip_file in zip_files:

    # Check file exists
    if not os.path.exists(zip_file):
        print(f"{zip_file} not found")
        continue

    # Create extraction folder
    extract_folder = zip_file.replace(".zip", "")

    # Extract ZIP
    with zipfile.ZipFile(zip_file, 'r') as zip_ref:
        zip_ref.extractall(extract_folder)

    print(f"\nExtracted: {zip_file}")

    # Walk through extracted files
    for root, dirs, files in os.walk(extract_folder):

        for file_name in files:

            file_path = os.path.join(root, file_name)

            # -------- PDF Processing --------
            if file_name.lower().endswith(".pdf"):

                print(f"\nProcessing PDF: {file_name}")

                try:
                    file = open(file_path, "rb")

                    reader = PyPDF2.PdfReader(file)

                    text = ""

                    for page in reader.pages:
                        extracted = page.extract_text()

                        if extracted:
                            text += extracted

                    file.close()

                    output_file = file_name.replace(".pdf", ".txt")

                    with open(output_file, "w", encoding="utf-8") as f:
                        f.write(text)

                    print(f"PDF text extracted to {output_file}")

                except Exception as e:
                    print(f"Error processing PDF {file_name}: {e}")

            # -------- Excel Processing --------
            elif file_name.lower().endswith(".xlsx"):

                print(f"\nProcessing Excel: {file_name}")

                try:
                    df = pd.read_excel(file_path)

                    text = df.to_string()

                    output_file = file_name.replace(".xlsx", ".txt")

                    with open(output_file, "w", encoding="utf-8") as f:
                        f.write(text)

                    print(f"Excel text extracted to {output_file}")

                except Exception as e:
                    print(f"Error processing Excel {file_name}: {e}")

print("\nAll files processed successfully")
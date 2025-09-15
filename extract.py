import boto3
import pdfplumber
from io import BytesIO

# -----------------------------
# AWS S3 CONFIGURATION
# -----------------------------
bucket_name = "customer-activity1"
file_key = "customers/Nikhil Sai Resume.pdf"

# -----------------------------
# CONNECT TO S3
# -----------------------------
s3 = boto3.client("s3", region_name="ap-south-1")

# -----------------------------
# READ PDF DIRECTLY FROM S3
# -----------------------------
response = s3.get_object(Bucket=bucket_name, Key=file_key)
pdf_stream = BytesIO(response['Body'].read())   # in-memory file

# -----------------------------
# EXTRACT TEXT
# -----------------------------
extracted_text = ""
with pdfplumber.open(pdf_stream) as pdf:
    for page in pdf.pages:
        text = page.extract_text()
        if text:
            extracted_text += text + "\n"

            

print("\n✅ Extracted Resume Text:\n")
print(extracted_text[:500])

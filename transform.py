from extract import extracted_text
import re


def clean_text(text):
    text = text.encode("ascii", "ignore").decode()   # remove non-ASCII
    text = re.sub(r"\s+", " ", text)                # normalize spaces
    return text.strip()

cleaned_text = clean_text(extracted_text)

# Name (first non-empty line)
lines = [line.strip() for line in extracted_text.splitlines() if line.strip()]
name = lines[0] if lines else "Unknown"

# Email
emails = re.findall(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", cleaned_text)
email = emails[0] if emails else "Not Found"

# Phone
phones = re.findall(r"\+?\d[\d\s-]{8,}\d", cleaned_text)
phone = phones[0] if phones else "Not Found"

# LinkedIn / GitHub
linkedin = re.findall(r"(https?://[^\s]*linkedin[^\s]*)", cleaned_text)
github = re.findall(r"(https?://[^\s]*github[^\s]*)", cleaned_text)

# Skills
skills_match = re.search(r"Skills[:\-]?(.*?)(Education|Projects|Experience|$)", cleaned_text, re.IGNORECASE)
skills = skills_match.group(1).strip() if skills_match else "Not Found"

# Education
edu_match = re.search(r"Education[:\-]?(.*?)(Projects|Experience|Skills|$)", cleaned_text, re.IGNORECASE)
education = edu_match.group(1).strip() if edu_match else "Not Found"

# Experience
exp_match = re.search(r"(Experience|Work Experience)[:\-]?(.*?)(Education|Projects|Skills|$)", cleaned_text, re.IGNORECASE)
experience = exp_match.group(2).strip() if exp_match else "Not Found"

# Projects
proj_match = re.search(r"Projects[:\-]?(.*?)(Education|Experience|Skills|$)", cleaned_text, re.IGNORECASE)
projects = proj_match.group(1).strip() if proj_match else "Not Found"

# -----------------------------
# STRUCTURED RESULT
# -----------------------------
resume_data = {
    "name": name,
    "email": email,
    "phone": phone,
    "linkedin": linkedin[0] if linkedin else "Not Found",
    "github": github[0] if github else "Not Found",
    "skills": skills,
    "education": education,
    "experience": experience,
    "projects": projects
}

print("\n✅ Transformation complete!\n")
for key, value in resume_data.items():
    print(f"{key.capitalize()}: {value}")


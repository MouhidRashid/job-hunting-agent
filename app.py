import os
import csv
from datetime import datetime

JOB_DIR = "input_jobs"
RESUME_DIR = "input_resumes"
KB_DIR = "input_kb"
OUTPUT_DIR = "outputs"
TRACKER_DIR = "tracker"

KEYWORDS = ["python", "machine learning", "api", "git", "communication"]

def ensure_folders():
    for folder in [JOB_DIR, RESUME_DIR, KB_DIR, OUTPUT_DIR, TRACKER_DIR]:
        os.makedirs(folder, exist_ok=True)

def read_files(folder):
    text = ""
    count = 0
    for file in os.listdir(folder):
        if file.endswith(".txt"):
            with open(os.path.join(folder, file), "r") as f:
                text += f.read().lower()
                count += 1
    return text, count

def extract_keywords(text):
    return [k for k in KEYWORDS if k in text]

def compare(job, resume):
    matched = [k for k in job if k in resume]
    missing = [k for k in job if k not in resume]
    score = int((len(matched)/len(job))*100) if job else 0
    return matched, missing, score

def save(path, content):
    with open(path, "w") as f:
        f.write(content)

def create_tracker():
    path = os.path.join(TRACKER_DIR, "applications.csv")
    if not os.path.exists(path):
        with open(path, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["id","company","role","status"])
            writer.writerow(["APP-001","ABC Tech","AI Intern","Not Applied"])
    return path

def generate_reminders():
    path = os.path.join(TRACKER_DIR, "applications.csv")
    text = "Reminders:\n"
    with open(path, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row["status"] == "Not Applied":
                text += f"{row['id']}: Apply for {row['role']} at {row['company']}\n"
    return text

def run():
    ensure_folders()

    job_text, j = read_files(JOB_DIR)
    resume_text, r = read_files(RESUME_DIR)
    kb_text, k = read_files(KB_DIR)

    if j == 0 or r == 0 or k == 0:
        print("Add files in all input folders")
        return

    job_skills = extract_keywords(job_text)
    resume_skills = extract_keywords(resume_text)

    matched, missing, score = compare(job_skills, resume_skills)

    job_report = "Job Skills:\n" + "\n".join(job_skills)
    gap_report = f"Matched: {matched}\nMissing: {missing}\nScore: {score}%"
    resume_suggestions = "Add these skills:\n" + "\n".join(missing)

    questions = "Interview Questions:\n"
    for skill in job_skills:
        questions += f"- Explain {skill}\n"

    create_tracker()
    reminders = generate_reminders()

    save("outputs/job_analysis.txt", job_report)
    save("outputs/skill_gap.txt", gap_report)
    save("outputs/resume_tips.txt", resume_suggestions)
    save("outputs/questions.txt", questions)
    save("tracker/reminders.txt", reminders)

    print("Agent Completed Successfully ✅")

if __name__ == "__main__":
    run()
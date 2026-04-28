import os
import csv

# ---------------- FOLDERS ----------------
JOB_DIR = "input_jobs"
RESUME_DIR = "input_resumes"
KB_DIR = "input_kb"
OUTPUT_DIR = "outputs"
TRACKER_DIR = "tracker"

# ---------------- KEYWORDS ----------------
KEYWORDS = [
    "python", "machine learning", "api", "git",
    "communication", "problem solving", "sql",
    "data", "pandas", "numpy", "flask"
]

# ---------------- SETUP ----------------
def ensure_folders():
    for f in [JOB_DIR, RESUME_DIR, KB_DIR, OUTPUT_DIR, TRACKER_DIR]:
        os.makedirs(f, exist_ok=True)

# ---------------- READ FILES ----------------
def read_files(folder):
    text = ""
    for file in os.listdir(folder):
        if file.endswith(".txt"):
            with open(os.path.join(folder, file), "r", encoding="utf-8") as f:
                text += f.read().lower()
    return text

# ---------------- EXTRACT SKILLS ----------------
def extract(text):
    return [k for k in KEYWORDS if k in text]

# ---------------- COMPARE ----------------
def compare(job_skills, resume_skills):
    matched = [k for k in job_skills if k in resume_skills]
    missing = [k for k in job_skills if k not in resume_skills]
    score = int((len(matched)/len(job_skills))*100) if job_skills else 0
    return matched, missing, score

# ---------------- TRACKER ----------------
def create_tracker():
    path = os.path.join(TRACKER_DIR, "applications.csv")
    if not os.path.exists(path):
        with open(path, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["id","company","role","status"])
            writer.writerow(["APP-001","ABC Tech","AI Intern","Not Applied"])
    return path

# ---------------- REMINDERS ----------------
def reminders():
    path = os.path.join(TRACKER_DIR, "applications.csv")
    text = "REMINDERS\n---------\n"

    with open(path, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row["status"] == "Not Applied":
                text += f"{row['id']} -> Apply soon\n"
            elif row["status"] == "Applied":
                text += f"{row['id']} -> Follow up\n"
            elif row["status"] == "Interview Scheduled":
                text += f"{row['id']} -> Prepare interview\n"

    return text

# ---------------- INTERVIEW QUESTIONS ----------------
def interview(job_skills):
    q = "INTERVIEW QUESTIONS\n-------------------\n"

    for s in job_skills:
        q += f"- Explain {s}\n"
        q += f"- Where used {s}?\n"

    q += "\nHR QUESTIONS:\n"
    q += "- Tell me about yourself\n"
    q += "- Why this job?\n"
    q += "- Strengths and weaknesses\n"
    return q

# ---------------- MENU ----------------
def menu():
    print("\n===== JOB HUNTING AGENT =====")
    print("1. Run Full Analysis")
    print("2. View Job Analysis")
    print("3. View Skill Gap")
    print("4. View Resume Tips")
    print("5. View Interview Questions")
    print("6. View Tracker Reminders")
    print("7. Exit")
    print("8. Quick Recheck (OR Option)")

# ---------------- MAIN ----------------
def run():
    ensure_folders()

    job_skills = []
    resume_skills = []
    matched = []
    missing = []
    score = 0

    while True:
        menu()
        choice = input("\nEnter choice: ")

        # ---------------- FULL ANALYSIS ----------------
        if choice == "1":
            job_text = read_files(JOB_DIR)
            resume_text = read_files(RESUME_DIR)
            kb_text = read_files(KB_DIR)

            job_skills = extract(job_text)
            resume_skills = extract(resume_text)

            matched, missing, score = compare(job_skills, resume_skills)

            job_report = "JOB ANALYSIS\n" + "\n".join(job_skills)
            gap_report = f"""
SKILL GAP REPORT
----------------
Matched: {matched}
Missing: {missing}
Score: {score}%
"""

            resume_tips = "RESUME TIPS:\n" + "\n".join(missing)
            interview_q = interview(job_skills)

            create_tracker()
            rem = reminders()

            os.makedirs(OUTPUT_DIR, exist_ok=True)

            open("outputs/job_analysis.txt","w",encoding="utf-8").write(job_report)
            open("outputs/skill_gap.txt","w",encoding="utf-8").write(gap_report)
            open("outputs/resume_tips.txt","w",encoding="utf-8").write(resume_tips)
            open("outputs/interview_questions.txt","w",encoding="utf-8").write(interview_q)
            open("tracker/reminders.txt","w",encoding="utf-8").write(rem)

            print("\n✔ FULL ANALYSIS COMPLETED")

        # ---------------- VIEW FILES ----------------
        elif choice == "2":
            print(open("outputs/job_analysis.txt","r",encoding="utf-8").read())

        elif choice == "3":
            print(open("outputs/skill_gap.txt","r",encoding="utf-8").read())

        elif choice == "4":
            print(open("outputs/resume_tips.txt","r",encoding="utf-8").read())

        elif choice == "5":
            print(open("outputs/interview_questions.txt","r",encoding="utf-8").read())

        elif choice == "6":
            print(open("tracker/reminders.txt","r",encoding="utf-8").read())

        # ---------------- QUICK RECHECK (OR OPTION) ----------------
        elif choice == "8":
            job_text = read_files(JOB_DIR)
            resume_text = read_files(RESUME_DIR)

            job_skills = extract(job_text)
            resume_skills = extract(resume_text)

            matched, missing, score = compare(job_skills, resume_skills)

            print("\nQUICK RECHECK RESULT")
            print("Matched Skills:", matched)
            print("Missing Skills:", missing)
            print("Match Score:", score, "%")

        # ---------------- EXIT ----------------
        elif choice == "7":
            print("Exiting Agent... 👋")
            break

        else:
            print("Invalid choice ❌")

# ---------------- RUN ----------------
if __name__ == "__main__":
    run()
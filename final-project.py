import os
import zipfile
from datetime import datetime
import subprocess
#-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-
def get_score(prompt):
    while True:
        try:
            score = int(input(prompt))
            if 1 <= score <= 4:
                return score
        except ValueError:
            pass
        print("Invalid entry — enter a number from 1 to 4.")

def make_directory(base="feedback"):
    dir_ts = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    dirname = f"{base}_{dir_ts}"
    os.makedirs(dirname)
    return dirname, dir_ts

def write_feedback_file(directory, student, content):
    fb_ts = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    filename = f"{student}_{fb_ts}_feedback.txt"
    path = os.path.join(directory, filename)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    return path

def open_file(path):
    try:
        subprocess.Popen(["nano", path])
    except Exception:
        print(f"Error opening file")

def create_zip(directory, ts):
    zip_dir = "feedback_archive"
    os.makedirs(zip_dir)
    zip_path = os.path.join(zip_dir, f"feedback_{ts}.zip")
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as z:
        for fname in os.listdir(directory):
            fullpath = os.path.join(directory, fname)
            z.write(fullpath, arcname=fname)
    return zip_path
#-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-
performance_map = {
    1: "performed at a basic level.",
    2: "performed satisfactorily.",
    3: "performed well throughout.",
    4: "performed at an excellent standard!"
}

understanding_map = {
    1: "demonstrated a limited understanding of core concepts.",
    2: "demonstrated a reasonable understanding of the material.",
    3: "demonstrated a strong and consistent understanding of concepts taught.",
    4: "demonstrated excellent comprehension and broader insight."
}

contribution_map = {
    1: "rarely contributed to discussions.",
    2: "sometimes contributed but could increase participation.",
    3: "regularly contributed to class and discussions.",
    4: "consistently contributed valuable input."
}

lab_map = {
    1: "completed lab work at a minimal level.",
    2: "completed most lab activities satisfactorily.",
    3: "completed lab tasks well and consistently.",
    4: "excelled in all lab-based tasks."
}

punctuality_map = {
    1: "was frequently late and must work on punctuality.",
    2: "was occasionally late but showed improvement.",
    3: "was punctual for the majority of sessions.",
    4: "was consistently punctual throughout the module."
}

engagement_map = {
    1: "engaged minimally and should increase participation.",
    2: "engaged at a basic level, showing room for improvement.",
    3: "engaged well with lessons and activities.",
    4: "engaged at an excellent level, showing enthusiasm."
}

further_study_map = {
    1: "should review foundational concepts to strengthen understanding.",
    2: "would benefit from revisiting key topics.",
    3: "is encouraged to continue building on this good performance.",
    4: "is encouraged to explore advanced topics for further growth."
}
#-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-
def generate_feedback(student, scores):
    return (
        f"General comments\n"
        f"{student} {performance_map[scores['overall']]} "
        f"They {understanding_map[scores['understanding']]} "
        f"They also {contribution_map[scores['contribution']]} "
        f"In terms of lab work, they {lab_map[scores['lab']]}\n\n"
        
        f"Learner Punctuality and engagement\n"
        f"{student} {punctuality_map[scores['punctuality']]} "
        f"Additionally, they {engagement_map[scores['engagement']]}\n\n"
        
        f"Further Study\n"
        f"{student} {further_study_map[scores['further_study']]}\n"
    )
#-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-
def main():
    students = ["Alice", "Bob", "Mark"]

    feedback_dir, dir_ts = make_directory()

    for student in students:
        print(f"\nEntering scores for {student}")

        scores = {
            "overall": get_score("Overall performance (1 – 4): "),
            "understanding": get_score("General understanding (1 – 4): "),
            "contribution": get_score("Contribution level (1 – 4): "),
            "lab": get_score("Lab completion (1 – 4): "),
            "punctuality": get_score("Punctuality (1 – 4): "),
            "engagement": get_score("Engagement (1 – 4): "),
            "further_study": get_score("Further study level (1 – 4): ")
        }

        content = generate_feedback(student, scores)
        file_path = write_feedback_file(feedback_dir, student, content)
        print(f"Saved: {file_path}")

        open_file(file_path)

    zip_path = create_zip(feedback_dir, dir_ts)
    print(f"\nZIP archive created: {zip_path}")
    print("\nAll tasks complete.\n")


if __name__ == "__main__":
    main()
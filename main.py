import tkinter as tk
from tkinter import filedialog, messagebox
import cv2
import pytesseract
import re


# Tesseract location
pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)


# Read career paths
knowledge = {}

with open("knowledge_base.txt", "r", encoding="utf-8") as file:

    for line in file:

        if ":" in line:

            path_name, skills = line.split(":", 1)

            knowledge[path_name.strip()] = {
                skill.strip().lower()
                for skill in skills.split(",")
            }


# Read CV
def read_cv(file_path):

    # Read text file
    if file_path.lower().endswith(".txt"):

        with open(file_path, "r", encoding="utf-8") as file:
            return file.read().lower()


    # Read image file
    elif file_path.lower().endswith(
        (".jpg", ".jpeg", ".png")
    ):

        image = cv2.imread(file_path)

        if image is None:
            raise ValueError("Cannot read this image.")

        # Convert image to grayscale
        gray = cv2.cvtColor(
            image,
            cv2.COLOR_BGR2GRAY
        )

        # Resize image
        gray = cv2.resize(
            gray,
            None,
            fx=2,
            fy=2
        )

        # Improve image contrast
        gray = cv2.threshold(
            gray,
            0,
            255,
            cv2.THRESH_BINARY + cv2.THRESH_OTSU
        )[1]

        # Extract text using OCR
        cv_text = pytesseract.image_to_string(
            gray,
            lang="eng",
            config="--psm 6"
        )

        return cv_text.lower()

    else:

        raise ValueError("Unsupported file format.")


# Analyze CV
def analyze_cv():

    file_path = filedialog.askopenfilename(
        title="Upload CV",
        filetypes=[
            ("CV Files", "*.txt *.jpg *.jpeg *.png"),
            ("Text Files", "*.txt"),
            ("Images", "*.jpg *.jpeg *.png")
        ]
    )

    if not file_path:
        return

    try:

        # Extract CV text
        cv_text = read_cv(file_path)

        result.delete("1.0", tk.END)

        result.insert(
            tk.END,
            "===== CV ANALYSIS =====\n\n"
        )

        if not cv_text.strip():

            result.insert(
                tk.END,
                "No text found in this CV."
            )

            return


        # Find available skills
        all_skills = set()

        for skills in knowledge.values():

            all_skills.update(skills)


        # Extract user skills
        user_skills = set()

        for skill in all_skills:

            pattern = (
                r"(?<!\w)" +
                re.escape(skill) +
                r"(?!\w)"
            )

            if re.search(pattern, cv_text):

                user_skills.add(skill)


        # Display found skills
        result.insert(
            tk.END,
            "Skills Found:\n\n"
        )

        if user_skills:

            for skill in sorted(user_skills):

                result.insert(
                    tk.END,
                    "- " + skill + "\n"
                )

        else:

            result.insert(
                tk.END,
                "No known skills found.\n"
            )


        # Calculate career paths
        best_path = ""
        max_percentage = 0

        result.insert(
            tk.END,
            "\n===== CAREER PATHS =====\n"
        )


        for path, required_skills in knowledge.items():

            common_skills = (
                user_skills.intersection(required_skills)
            )

            score = len(common_skills)

            percentage = (
                score / len(required_skills)
            ) * 100


            result.insert(
                tk.END,
                f"\n{path}\n"
            )

            result.insert(
                tk.END,
                f"Match: {percentage:.1f}%\n"
            )


            # Find missing skills
            missing_skills = (
                required_skills - user_skills
            )
            if missing_skills:

                result.insert(
                    tk.END,
                    "Skills to learn: "
                    + ", ".join(sorted(missing_skills))
                    + "\n"
                )


            # Find best path
            if percentage > max_percentage:

                max_percentage = percentage
                best_path = path


        # Display recommendation
        result.insert(
            tk.END,
            "\n============================\n"
        )

        result.insert(
            tk.END,
            "RECOMMENDED CAREER PATH\n\n"
        )

        if best_path:

            result.insert(
                tk.END,
                best_path + "\n"
            )

            result.insert(
                tk.END,
                f"Match: {max_percentage:.1f}%\n"
            )

        else:

            result.insert(
                tk.END,
                "No recommendation available.\n"
            )


    except Exception as error:

        messagebox.showerror(
            "Analysis Error",
            str(error)
        )


# Create window
window = tk.Tk()

window.title(
    "Career Path Recommendation System"
)

window.geometry("800x650")


# Main title
title = tk.Label(
    window,
    text="Career Path Recommendation System",
    font=("Arial", 20, "bold")
)

title.pack(pady=20)


# Upload button
upload_button = tk.Button(
    window,
    text="Upload CV",
    command=analyze_cv,
    font=("Arial", 14),
    width=20
)

upload_button.pack(pady=10)


# Results area
result = tk.Text(
    window,
    width=90,
    height=30,
    font=("Arial", 11)
)

result.pack(
    padx=20,
    pady=20,
    fill="both",
    expand=True
)


# Run application
window.mainloop()
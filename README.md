Career Path Recommendation System

A Python-based desktop application that analyzes CVs, identifies existing technical skills, and recommends suitable career paths based on skill matching.

Features

* CV Analysis: Read CVs from TXT and image files (JPG, JPEG, PNG).
* OCR Integration: Extract text from CV images using Tesseract OCR.
* Image Processing: Preprocess images using OpenCV to improve text extraction.
* Skill Detection: Identify technical skills using Python Regular Expressions.
* Career Path Matching: Compare detected skills against a structured knowledge base.
* Match Percentage: Calculate compatibility percentages for available career paths.
* Missing Skills Identification: Display skills users need to develop for each career path.
* Career Recommendation: Recommend the career path with the highest matching percentage.
* Desktop Interface: Provide an interactive graphical interface using Tkinter.

Technologies Used

* Python
* Tkinter
* OpenCV
* Tesseract OCR
* Pytesseract
* Regular Expressions

Project Structure

CV-Recommendation-System/

│

├── main.py

├── knowledge_base.txt

├── requirements.txt

├── README.md

└── .gitignore

Installation

1. Clone the repository

git clone https://github.com/YOUR-USERNAME/cv-recommendation-system.git
cd cv-recommendation-system

2. Create a virtual environment

python -m venv .venv

Activate it on Windows:

.venv\Scripts\activate

3. Install dependencies

pip install -r requirements.txt

4. Install Tesseract OCR

Install Tesseract OCR separately on your system.

The application currently uses this Windows installation path:

C:\Program Files\Tesseract-OCR\tesseract.exe

If Tesseract is installed elsewhere, update the executable path in main.py.

Usage

Run the application:

python main.py

1. Launch the desktop application.
2. Click Upload CV.
3. Select a supported CV file.
4. Review the detected skills.
5. Explore career path compatibility percentages.
6. Review missing skills and the recommended career path.

Knowledge Base

Career paths and their required skills are stored in knowledge_base.txt.

Each line follows this format:

Career Path: skill1, skill2, skill3

This allows career paths and their required skills to be maintained through the knowledge base.

Supported File Formats

* TXT
* JPG
* JPEG
* PNG

Note: PDF files are not currently supported.

Future Improvements

* Add PDF CV support.
* Improve skill extraction and matching accuracy.
* Introduce a more advanced recommendation algorithm.
* Support additional languages for CV analysis.

Author

Feras Alkhoury

GitHub: https://github.com/feras-alkhoury

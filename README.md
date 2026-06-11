# Resume Analyzer

A simple Python application that analyzes resumes and provides feedback based on skills, keywords, and resume sections.

## Features

- Read resume from a text file
- Detect common technical skills
- Calculate resume score
- Check important resume sections
- Suggest improvements

## Technologies Used

- Python 3
- File Handling
- String Processing

## Project Structure

```text
resume-analyzer/
│
├── resume_analyzer.py
├── sample_resume.txt
├── README.md
```

## How to Run

1. Clone the repository

```bash
git clone https://github.com/yourusername/resume-analyzer.git
```

2. Run the script

```bash
python resume_analyzer.py
```

3. Enter the resume file name

Example:

```text
Enter resume filename: sample_resume.txt
```

## Sample Output

```text
Resume Score: 75/100

Skills Found:
Python
SQL
Git

Suggestions:
- Add Projects section
- Add Certifications section
```

## Future Improvements

- PDF Resume Support
- NLP-based Analysis
- ATS Compatibility Check
- Skill Recommendations

## License

MIT License

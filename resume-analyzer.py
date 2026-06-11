SKILLS = [
    "python",
    "java",
    "c++",
    "sql",
    "html",
    "css",
    "javascript",
    "git",
    "django",
    "flask",
    "react"
]

SECTIONS = [
    "education",
    "skills",
    "projects",
    "experience",
    "certifications"
]


def analyze_resume(filename):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            text = file.read().lower()

        found_skills = []

        for skill in SKILLS:
            if skill in text:
                found_skills.append(skill.title())

        score = len(found_skills) * 10

        print("\n===== Resume Analysis Report =====")
        print(f"\nResume Score: {score}/100")

        print("\nSkills Found:")
        if found_skills:
            for skill in found_skills:
                print("-", skill)
        else:
            print("No skills detected.")

        print("\nSuggestions:")

        for section in SECTIONS:
            if section not in text:
                print(f"- Add {section.title()} section")

    except FileNotFoundError:
        print("Resume file not found!")


filename = input("Enter resume filename: ")
analyze_resume(filename)
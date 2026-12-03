
# ==========================================
# CODERUSH - SKILL LIBRARY
# LAPTOP 3 - MEMBER 3
# ==========================================

import json
import os


class SkillLibrary:

    def __init__(self, filename="skills.json"):
        self.filename = filename
        self.skills = self.load_skills()

    def load_skills(self):

        if os.path.exists(self.filename):
            with open(self.filename, "r") as file:
                return json.load(file)

        return {}

    def save_skills(self):

        with open(self.filename, "w") as file:
            json.dump(self.skills, file, indent=4)

    def add_skill(self, student, skill, level):

        if student not in self.skills:
            self.skills[student] = {}

        self.skills[student][skill] = {
            "level": level,
            "status": "Active"
        }

        self.save_skills()

        print("Skill added successfully!")

    def view_skills(self, student):

        if student in self.skills:
            print("\nSkills of", student)

            for skill, details in self.skills[student].items():
                print(
                    skill,
                    "- Level:",
                    details["level"],
                    "- Status:",
                    details["status"]
                )
        else:
            print("No skills found.")

    def delete_skill(self, student, skill):

        if student in self.skills and skill in self.skills[student]:
            del self.skills[student][skill]
            self.save_skills()
            print("Skill deleted successfully!")
        else:
            print("Skill not found.")


# TEST SKILL LIBRARY

if __name__ == "__main__":

    library = SkillLibrary()

    library.add_skill(
        "Student1",
        "Python Programming",
        "Beginner"
    )

    library.add_skill(
        "Student1",
        "Problem Solving",
        "Intermediate"
    )

    library.view_skills("Student1")

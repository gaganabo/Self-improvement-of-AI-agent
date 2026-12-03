
# ==========================================
# CODERUSH - SKILL VERSIONING
# LAPTOP 3 - MEMBER 3
# ==========================================

import json
import os
from datetime import datetime


class SkillVersioning:

    def __init__(self, filename="skill_versions.json"):
        self.filename = filename
        self.history = self.load_history()

    def load_history(self):
        if os.path.exists(self.filename):
            with open(self.filename, "r") as file:
                return json.load(file)
        return {}

    def save_history(self):
        with open(self.filename, "w") as file:
            json.dump(self.history, file, indent=4)

    def update_skill(self, student, skill, level):

        if student not in self.history:
            self.history[student] = {}

        if skill not in self.history[student]:
            self.history[student][skill] = []

        versions = self.history[student][skill]

        new_version = {
            "version": len(versions) + 1,
            "level": level,
            "updated_at": datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            )
        }

        versions.append(new_version)
        self.save_history()

        print("Skill version updated successfully!")

    def show_history(self, student, skill):

        versions = self.history.get(student, {}).get(skill, [])

        print("\nSkill History:", skill)

        if not versions:
            print("No history found.")
            return

        for version in versions:
            print(
                "Version:", version["version"],
                "| Level:", version["level"],
                "| Date:", version["updated_at"]
            )


# TEST PROGRAM

if __name__ == "__main__":

    manager = SkillVersioning()

    manager.update_skill(
        "Student1", "Python", "Beginner"
    )

    manager.update_skill(
        "Student1", "Python", "Intermediate"
    )

    manager.update_skill(
        "Student1", "Python", "Advanced"
    )

    manager.show_history("Student1", "Python")

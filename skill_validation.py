
# ==========================================
# CODERUSH - SKILL VALIDATION
# LAPTOP 3 - MEMBER 3
# ==========================================

class SkillValidation:

    def validate_skill(self, student, skill, score):

        if not isinstance(score, (int, float)):
            return "Invalid score: enter a number."

        if not 0 <= score <= 100:
            return "Invalid score: enter 0 to 100."

        if score >= 85:
            level = "Advanced"
            status = "Passed"

        elif score >= 60:
            level = "Intermediate"
            status = "Passed"

        else:
            level = "Beginner"
            status = "Needs Improvement"

        result = {
            "student": student,
            "skill": skill,
            "score": score,
            "level": level,
            "status": status
        }

        print("\n--- SKILL VALIDATION RESULT ---")
        for key, value in result.items():
            print(f"{key.title()}: {value}")

        return result


# TEST PROGRAM

if __name__ == "__main__":

    validator = SkillValidation()

    validator.validate_skill(
        "Student1",
        "Python Programming",
        90
    )

    validator.validate_skill(
        "Student2",
        "Problem Solving",
        65
    )

    validator.validate_skill(
        "Student3",
        "Java Programming",
        40
    )

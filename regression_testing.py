
# ==========================================
# CODERUSH - REGRESSION TESTING
# LAPTOP 3 - MEMBER 3
# ==========================================

import unittest

from lesson_generator import LessonGenerator
from skill_library import SkillLibrary
from skill_versioning import SkillVersioning
from skill_validation import SkillValidation


class CodeRushTests(unittest.TestCase):

    def test_lesson_generation(self):
        generator = LessonGenerator()
        lesson = generator.generate_lesson(
            "Python", "Beginner", "Loops"
        )
        self.assertEqual(lesson["topic"], "Python")

    def test_skill_library(self):
        library = SkillLibrary("test_skills.json")
        library.add_skill("TestStudent", "Python", "Beginner")

        self.assertIn("TestStudent", library.skills)
        self.assertIn("Python", library.skills["TestStudent"])

    def test_skill_versioning(self):
        manager = SkillVersioning("test_versions.json")
        manager.update_skill("TestStudent", "Python", "Beginner")
        manager.update_skill("TestStudent", "Python", "Advanced")

        history = manager.history["TestStudent"]["Python"]
        self.assertEqual(len(history), 2)
        self.assertEqual(history[1]["level"], "Advanced")

    def test_skill_validation(self):
        validator = SkillValidation()
        result = validator.validate_skill(
            "TestStudent", "Python", 90
        )

        self.assertEqual(result["level"], "Advanced")
        self.assertEqual(result["status"], "Passed")


if __name__ == "__main__":
    unittest.main(verbosity=2)


# ==========================================
# CODERUSH - LESSON GENERATION MODULE
# LAPTOP 3 - MEMBER 3
# ==========================================

from datetime import datetime


class LessonGenerator:

    def __init__(self):
        self.lessons = []

    def generate_lesson(self, topic, difficulty, weak_areas):

        lesson = {
            "lesson_id": len(self.lessons) + 1,
            "topic": topic,
            "difficulty": difficulty,
            "weak_areas": weak_areas,
            "created_at": datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            ),
            "objectives": [
                f"Understand the basics of {topic}",
                f"Practice important concepts in {topic}",
                f"Improve weak areas: {weak_areas}"
            ],
            "content": (
                f"This lesson focuses on {topic}. "
                f"It is designed at {difficulty} level "
                f"to help improve {weak_areas}."
            ),
            "practice_questions": [
                f"What is {topic}?",
                f"Explain the important concepts of {topic}.",
                f"Give an example of {topic}."
            ]
        }

        self.lessons.append(lesson)

        return lesson

    def show_lessons(self):

        for lesson in self.lessons:
            print("\nLesson ID:", lesson["lesson_id"])
            print("Topic:", lesson["topic"])
            print("Difficulty:", lesson["difficulty"])
            print("Content:", lesson["content"])
            print("Objectives:")

            for objective in lesson["objectives"]:
                print("-", objective)

            print("Practice Questions:")

            for question in lesson["practice_questions"]:
                print("-", question)


# ==========================================
# TEST THE LESSON GENERATOR
# ==========================================

if __name__ == "__main__":

    generator = LessonGenerator()

    generator.generate_lesson(
        topic="Python Programming",
        difficulty="Beginner",
        weak_areas="Loops and Functions"
    )

    generator.show_lessons()

# ==========================================
# CODERUSH - MEMORY SCORING
# LAPTOP 3 - MEMBER 3
# ==========================================

class MemoryScoring:

    def calculate_score(self, importance, usage, recency):
        """
        Calculate a memory score using:
        - Importance: 0 to 10
        - Usage: 0 to 10
        - Recency: 0 to 10
        """

        if not all(isinstance(x, (int, float))
                   for x in [importance, usage, recency]):
            return "Error: Scores must be numbers."

        if not all(0 <= x <= 10
                   for x in [importance, usage, recency]):
            return "Error: Scores must be between 0 and 10."

        score = (
            importance * 0.5 +
            usage * 0.3 +
            recency * 0.2
        )

        return round(score, 2)


if __name__ == "__main__":
    memory = MemoryScoring()

    result = memory.calculate_score(9, 8, 7)

    print("===== MEMORY SCORING =====")
    print("Importance: 9")
    print("Usage: 8")
    print("Recency: 7")
    print("Memory Score:", result)

# ==========================================
# CODERUSH - BENCHMARK TESTING
# LAPTOP 3 - MEMBER 3
# ==========================================

import time


def benchmark_test():

    print("\n===== CODERUSH BENCHMARK TEST =====")

    # Test 1: Basic calculation
    start = time.perf_counter()

    for i in range(100000):
        result = i * 2

    end = time.perf_counter()

    calculation_time = end - start

    print("\nCalculation Test")
    print("Time:", round(calculation_time, 6), "seconds")

    # Test 2: List processing
    start = time.perf_counter()

    numbers = list(range(100000))
    even_numbers = [n for n in numbers if n % 2 == 0]

    end = time.perf_counter()

    processing_time = end - start

    print("\nList Processing Test")
    print("Time:", round(processing_time, 6), "seconds")

    # Test 3: Dictionary processing
    start = time.perf_counter()

    skills = {
        f"Skill{i}": i
        for i in range(10000)
    }

    end = time.perf_counter()

    dictionary_time = end - start

    print("\nDictionary Test")
    print("Time:", round(dictionary_time, 6), "seconds")

    print("\n===== BENCHMARK SUMMARY =====")
    print("All three tests completed successfully.")


if __name__ == "__main__":
    benchmark_test()

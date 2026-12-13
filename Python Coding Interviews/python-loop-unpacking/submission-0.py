from typing import List, Tuple


def best_student(scores: List[Tuple[str, int]]) -> str:
    high_score = 0
    high_student = None
    for item in scores:
        student, score = item
        if score > high_score:
            high_student = student
            high_score = score

    return high_student
    



# do not modify below this line
print(best_student([("Alice", 90), ("Bob", 80), ("Charlie", 70)]))
print(best_student([("Alice", 90), ("Bob", 80), ("Charlie", 100)]))
print(best_student([("Alice", 90), ("Bob", 100), ("Charlie", 70)]))
print(best_student([("Alice", 90), ("Bob", 90), ("Charlie", 80), ("David", 100)]))

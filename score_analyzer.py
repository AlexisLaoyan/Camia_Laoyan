scores = []
print("Enter 5 Computer Science quiz scores")
for i in range(1,6):
    score = int(input(f"Enter score for quiz {i}: "))
    scores.append(score)

num_quizzes = len(scores)
total_score = sum(scores)
average = total_score / num_quizzes
highest_score = max(scores)
lowest_score = min(scores)
ascending_score = sorted(scores)
descending_score = ascending_score[::-1]

print("===== QUIZ SCORE REPORT=====")
print(f"Original Scores: {scores}")
print(f"Number of quizzes: {num_quizzes}")
print(f"Total Score: {total_score}")
print(f"Average Score: {average}")
print(f"Highest Score: {highest_score}")
print(f"Lowest Score: {lowest_score}")
print(f"Ascending Score: {ascending_score}")
print(f"Descending Score: {descending_score}")
print(f"Original SCores: {scores}")
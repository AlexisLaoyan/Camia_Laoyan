scores = []

for i in range(5):
    score = int(input(f"Enter Score {i + 1}: "))
    while score < 0 or score > 10:
        print("Invalid score! Enter a score from 0 to 10.")
        score = int(input(f"Enter Score {i + 1}: "))
    scores.append(score)

print(f"Original Scores: {scores}")

original_scores = scores.copy()
print("Backup successfully created.")

running = True
while running:
    print("\n===== JACKSTONES TOURNAMENT MENU =====")
    print("1. Display Scores")
    print("2. Add Score")
    print("3. Insert Score")
    print("4. Remove Score")
    print("5. Remove Last Score")
    print("6. Search Score")
    print("7. Generate Statistics")
    print("8. Sort Scores")
    print("9. Reverse Scores")
    print("10. Clear Scores")
    print("11. Restore Original Scores")
    print("12. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        print(f"Current Scores: {scores}")
    elif choice == 2:
        new_score = int(input("Enter score to add: "))
        while new_score < 0 or new_score > 10:
            print("Invalid score! Enter a score from 0 to 10.")
            new_score = int(input("Enter score to add: "))
        scores.append(new_score)
        print(f"Updated Scores: {scores}")
    elif choice == 3:
        new_score = int(input("Enter score to insert: "))
        while new_score < 0 or new_score > 10:
            print("Invalid score! Enter a score from 0 to 10.")
            new_score = int(input("Enter score to insert: "))

        index = int(input(f"Enter index position (0 to {len(scores)}): "))
        if 0 <= index <= len(scores):
            scores.insert(index, new_score)
            print(f"Updated Scores: {scores}")
        else:
            print(f"Invalid index! Enter an index from 0 to {len(scores)}.")
    elif choice == 4:
        if not scores:
            print("Score list is empty.")
        else:
            target = int(input("Enter score to remove: "))
            while target < 0 or target > 10:
                print("Invalid score! Enter a score from 0 to 10.")
                target = int(input("Enter score to remove: "))

            if target in scores:
                scores.remove(target)
                print(f"Updated Scores: {scores}")
            else:
                print("Score not found in the list.")
    elif choice == 5:
        if not scores:
            print("Score list is empty.")
        else:
            removed_score = scores.pop()
            print(f"Removed Score: {removed_score}")
            print(f"Updated Scores: {scores}")
    elif choice == 6:
        if not scores:
            print("Score list is empty.")
        else:
            target = int(input("Enter score to search: "))
            while target < 0 or target > 10:
                print("Invalid score! Enter a score from 0 to 10.")
                target = int(input("Enter score to search: "))

            occurrences = scores.count(target)
            if occurrences > 0:
                first_index = scores.index(target)
                print(f"Number of Occurrences: {occurrences}")
                print(f"First Index: {first_index}")
            else:
                print("Score not found in the list.")
    elif choice == 7:
        if not scores:
            print("Cannot generate statistics. Score list is empty.")
        else:
            count = len(scores)
            total = sum(scores)
            average = total / count
            highest = max(scores)
            lowest = min(scores)
            print("===== SCORE STATISTICS =====")
            print(f"Scores: {scores}")
            print(f"Number of Scores: {count}")
            print(f"Total Score: {total}")
            print(f"Average Score: {average:.2f}")
            print(f"Highest Score: {highest}")
            print(f"Lowest Score: {lowest}")
    elif choice == 8:
        if not scores:
            print("Score list is empty.")
        else:
            print("[A] Ascending")
            print("[D] Descending")
            order = input("Enter sorting order: ").strip().upper()
            if order == "A":
                ascending_score = sorted(scores)
                print(f"Sorted Scores: {ascending_score}")
            elif order == "D":
                ascending_score = sorted(scores)
                descending_score = ascending_score[::-1]
                print(f"Sorted Scores: {descending_score}")
            else:
                print("Invalid sorting order! Enter A or D.")
    elif choice == 9:
        if not scores:
            print("Score list is empty.")
        else:
            scores.reverse()
            print(f"Reversed Scores: {scores}")

    elif choice == 10:
        scores.clear()
        print("All scores have been cleared.")
        print(f"Current Scores: {scores}")
    elif choice == 11:
        scores = original_scores.copy()
        print("Original scores successfully restored.")
        print(f"Current Scores: {scores}")
    elif choice == 12:
        print("Thank you for using the system!")
        running = False
    else:
        print("Invalid choice! Enter a number from 1 to 12.")

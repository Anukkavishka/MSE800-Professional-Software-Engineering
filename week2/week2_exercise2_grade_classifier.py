# Grade Classifier Exercise

# Let's get differernt list of scores from the user
list_of_scores = input("Enter the scores separated by commas: ").split(',')
scores = [float(score) for score in list_of_scores]

#print(scores)
list_of_scores_with_grades = []

# Classify each score with a grade and store it in the list
for score in scores:
    if score >= 90:
        #print(f"Score {score} is an A")
        list_of_scores_with_grades.append((score, 'A')) #using a tuple list to store otherwise we cannot store complex data like score and grade together
    elif score >= 80:
        #print(f"Score {score} is a B")
        list_of_scores_with_grades.append((score, 'B'))
    elif score >= 70:
        #print(f"Score {score} is a C")
        list_of_scores_with_grades.append((score, 'C'))
    elif score >= 60:
        #print(f"Score {score} is a D")
        list_of_scores_with_grades.append((score, 'D'))
    else:
        #print(f"Score {score} is an F")
        list_of_scores_with_grades.append((score, 'F'))

#print("List of scores with grades:", list_of_scores_with_grades)

# Output the scores with their grades
for score, grade in list_of_scores_with_grades:
    print(f"Score {score:.1f} has grade {grade}")
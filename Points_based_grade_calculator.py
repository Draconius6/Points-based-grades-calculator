# Points-Based Grade Calculator

# Get number of assignments from user
num_assignments = int(input("Enter the number of assignments: "))

# Initialize total points
total_points = 0

# Loop to get each assignment score
for i in range(1, num_assignments + 1):
    score = float(input(f"Enter score for assignment {i}: "))
    total_points += score

# Calculate percentage
percentage = (total_points / (num_assignments * 100)) * 100

# Display final percentage score
print("Point Based Calculator")
print(f"\nFinal Percentage Score: {percentage:.2f}%")

"""
Number List Statistics
Difficulty: Easy

Read numbers entered on one line and display their count, total,
average, smallest value, and largest value.

Example:
Input: 10 20 30 40
Output:
Count: 4
Total: 100
Average: 25.0
Smallest: 10.0
Largest: 40.0
"""

# Ask the user to enter numbers separated by spaces.
user_input = input("Enter numbers separated by spaces: ")

# Split the input into individual pieces and convert each one to a float.
# A list lets us store and process all the numbers together.
numbers = [float(value) for value in user_input.split()]

# Check that the user entered at least one number before calculating.
if not numbers:
    print("Please enter at least one number.")
else:
    # len() counts the values, sum() adds them, and min()/max() find
    # the smallest and largest values in the list.
    count = len(numbers)
    total = sum(numbers)
    average = total / count

    print("Count:", count)
    print("Total:", total)
    print("Average:", average)
    print("Smallest:", min(numbers))
    print("Largest:", max(numbers))

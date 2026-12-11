numbers = [12, 7, 25, 3, 18, 40, 9, 15, 22, 6]
marks = {"Ravi": 78, "Anita": 45, "Karan": 92, "Meena": 33, "Suresh": 60}
fruits = ["apple", "banana", "mango", "orange", "grapes"]
ages = [12, 18, 25, 17, 40, 16]
temperatures = [42, 35, 30, 25, 18, 10]




#Questions

# 1. Voting check (if/else)
# Using age, print "Eligible to vote" if age is 18 or more, otherwise print "Not eligible".

# for age in ages:
#     if age >= 18:
#         print("Eligible to vote")
#     else:
#         print("Not eligible")


# 2. Even or odd (if/else)
# Take a number from the user and print whether it is even or odd.

# number = int(input("enter a number "))
# if number%2 == 0: 
#     print("even")
# else:
#     print ("odd")

# 3. Weather message (if/elif/else)
# Using temperature: if above 35 print "Very hot", if between 25 and 35 print "Warm", if below 25 print "Cool".
  
# for temp in temperatures:
#     if temp > 35:
#         print("very hot")
#     elif 25 < temp > 35 :
#         print("warm")
#     else:
#         print("cool")




# 4. Grade finder (if/elif/else)
# For each student in marks, print their grade: 80+ is "A", 60-79 is "B", 40-59 is "C", below 40 is "Fail".
for mark in marks:
    if mark > 80:
        print("A")
    elif 60 < mark > 79:
        print("B")
    elif 40 < marks>59:
        print ("C")
    else :
        print("fail")




# 5. Print the list (for loop)
# Print every fruit in fruits, one per line.

# 6. Sum of numbers (for loop)
# Find and print the sum of all items in numbers without using sum().

# 7. Count even numbers (loop + if)
# Count how many numbers in numbers are even and print the count.

# 8. Largest number (loop + if)
# Find the largest number in numbers without using max().

# 9. Multiplication table (for loop with range)
# Take a number from the user and print its table up to 10.
# Example: 5 x 1 = 5, 5 x 2 = 10, and so on.

# 10. Countdown (while loop)
# Use a while loop to print numbers from 10 down to 1, then print "Liftoff!".

# Bonus Challenge

# Print only the students from marks who passed (40 or more), along with their marks.
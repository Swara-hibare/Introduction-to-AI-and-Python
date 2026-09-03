# Introduction to AI & Python

# 1. Variables
name = "Swara"
age = 19

print("Name:", name)
print("Age:", age)

# 2. List
subjects = ["Python", "AI", "Machine Learning"]
print("Subjects:", subjects)

# 3. Loop
print("Subjects are:")
for subject in subjects:
    print(subject)

# 4. Function
def greet(name):
    print("Hello", name)
    print("Welcome to AI and Python!")

greet(name)

# 5. Simple AI Example
marks = int(input("Enter your marks: "))

if marks >= 50:
    print("AI Prediction: Student may PASS")
else:
    print("AI Prediction: Student may NEED IMPROVEMENT")

from gpa import gpa_level
a=float(input("Enter first GPA: "))
b=float(input("Enter second GPA: "))
x=gpa_level(a);y=gpa_level(b)
print(f"For GPA {a:.3f} Result: {x}")
print(f"For GPA {b:.3f} Result: {y}")
print("Same level" if x==y else "Different level")

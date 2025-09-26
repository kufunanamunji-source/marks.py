
names = ["Alice", "Bob", "Charlie", "David", "Eve"]
marks = [85, 92, 78, 88, 95]

average = sum(marks) / len(marks)

for name, mark in zip(names, marks):
    grade = "A" if mark >= 90 else "B" if mark >= 80 else "C" if mark >= 70 else "F"
    print(f"{name}: {mark} – Grade {grade}")

print(f"Average marks: {average:.1f}")

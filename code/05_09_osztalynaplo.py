# 5. fejezet, mini projekt: Osztálynapló
# A # jellel kezdődő sorok megjegyzések: neked szólnak, a Python átugorja őket.


# --- Mini projekt: osztálynapló ---
grades = {
    "Anna": [5, 4, 5],
    "Béla": [3, 4, 2],
    "Cili": [4, 4, 5],
}

print("Diákok:", ", ".join(sorted(grades)))

name = input("Kinek írsz be jegyet? ").strip().capitalize()
new_grade = int(input("Jegy: "))

grades[name].append(new_grade)

student_grades = grades[name]
average = sum(student_grades) / len(student_grades)

print(f"{name} jegyei: {student_grades}")
print(f"Átlag: {average:.2f}")
print(f"Legjobb jegy: {max(student_grades)}")
print(f"Utolsó három: {student_grades[-3:]}")

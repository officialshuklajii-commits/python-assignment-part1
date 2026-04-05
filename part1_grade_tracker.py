# ============================================================
# Part 1: Python Basics & Control Flow
# Theme : Student Grade Tracker
# Author: Gaurav Anand Shukla  |  ID: BITSoM_BA_25111017
# File  : part1_grade_tracker.py
# ============================================================
# This script builds a command-line Student Grade Tracker that
# manages student data, computes results, and provides a
# summary report — using core Python concepts only.
# ============================================================


# ============================================================
# TASK 1 — Data Parsing & Profile Cleaning  (5 marks)
# ============================================================

# Raw student data: names have inconsistent spacing/casing,
# rolls are strings, and marks are a single comma-separated string.
raw_students = [
    {"name": "  ayesha SHARMA  ", "roll": "101", "marks_str": "88, 72, 95, 60, 78"},
    {"name": "ROHIT verma",        "roll": "102", "marks_str": "55, 68, 49, 72, 61"},
    {"name": "  Priya Nair  ",     "roll": "103", "marks_str": "91, 85, 88, 94, 79"},
    {"name": "karan MEHTA",        "roll": "104", "marks_str": "40, 55, 38, 62, 50"},
    {"name": "  Sneha pillai  ",   "roll": "105", "marks_str": "75, 80, 70, 68, 85"},
]

print("\n" + "=" * 55)
print("  TASK 1 — Data Parsing & Profile Cleaning")
print("=" * 55)

cleaned_students = []

for student in raw_students:
    # 1a. Strip leading/trailing whitespace and convert to Title Case
    clean_name  = student["name"].strip().title()

    # 1b. Convert roll number string → integer
    clean_roll  = int(student["roll"])

    # 1c. Split marks_str on ", " and convert each element to int
    clean_marks = [int(m.strip()) for m in student["marks_str"].split(",")]

    cleaned_students.append({
        "name":  clean_name,
        "roll":  clean_roll,
        "marks": clean_marks
    })

    # 2. Name validation — every word must contain ONLY alphabetic characters
    is_valid = all(word.isalpha() for word in clean_name.split())
    validity = "✓ Valid name" if is_valid else "✗ Invalid name"

    # 3. Print formatted profile card using f-strings
    print("=" * 32)
    print(f"Student : {clean_name}")
    print(f"Roll No : {clean_roll}")
    print(f"Marks   : {clean_marks}")
    print("=" * 32)
    print(f"         {validity}\n")

# 4. After processing all students, print roll 103 in ALL CAPS and lowercase
print("Roll No 103 — Special Display:")
for s in cleaned_students:
    if s["roll"] == 103:
        print(f"  ALL CAPS  : {s['name'].upper()}")
        print(f"  lowercase : {s['name'].lower()}")
        break


# ============================================================
# TASK 2 — Marks Analysis Using Loops & Conditionals  (8 marks)
# ============================================================

print("\n" + "=" * 55)
print("  TASK 2 — Marks Analysis Using Loops & Conditionals")
print("=" * 55)

student_name = "Ayesha Sharma"
subjects     = ["Math", "Physics", "CS", "English", "Chemistry"]
marks        = [88, 72, 95, 60, 78]


def get_grade(mark):
    """Return the letter grade for a given numeric mark."""
    if 90 <= mark <= 100:
        return "A+"
    elif 80 <= mark <= 89:
        return "A"
    elif 70 <= mark <= 79:
        return "B"
    elif 60 <= mark <= 69:
        return "C"
    else:
        return "F"


# --- Part 1: for loop — print each subject with marks and grade ---
print(f"\nStudent : {student_name}\n")
print(f"{'Subject':<14} {'Marks':>6}  Grade")
print("-" * 30)
for subject, mark in zip(subjects, marks):
    print(f"  {subject:<12} {mark:>6}  {get_grade(mark)}")

# --- Part 2: Compute and print summary statistics ---
total_marks  = sum(marks)
avg_marks    = round(total_marks / len(marks), 2)
highest_mark = max(marks)
lowest_mark  = min(marks)
highest_subj = subjects[marks.index(highest_mark)]
lowest_subj  = subjects[marks.index(lowest_mark)]

print(f"\nTotal Marks      : {total_marks}")
print(f"Average Marks    : {avg_marks}")
print(f"Highest Scoring  : {highest_subj} ({highest_mark})")
print(f"Lowest Scoring   : {lowest_subj} ({lowest_mark})")

# --- Part 3: while loop — simulate marks-entry system ---
print("\n--- Marks Entry System (type 'done' to stop) ---")

# Work on copies so the original lists remain intact
new_subjects = list(subjects)
new_marks    = list(marks)
added_count  = 0

while True:
    subject_input = input("Enter subject name (or 'done' to stop): ").strip()

    if subject_input.lower() == "done":
        break

    marks_input = input(f"Enter marks for '{subject_input}' (0–100): ").strip()

    # Guard: non-numeric input → warning, do NOT crash, do NOT add
    try:
        mark_val = float(marks_input)
    except ValueError:
        print("  ⚠ Warning: Please enter a numeric value. Entry not added.")
        continue

    # Guard: out-of-range → warning, do NOT add
    if not (0 <= mark_val <= 100):
        print("  ⚠ Warning: Marks must be between 0 and 100. Entry not added.")
        continue

    # Valid entry — add to tracking lists
    new_subjects.append(subject_input)
    new_marks.append(int(mark_val))
    added_count += 1
    print(f"  ✓ Added '{subject_input}' with marks {int(mark_val)}.")

# Always print count and updated average after the loop
print(f"\nNew subjects added : {added_count}")
updated_avg = round(sum(new_marks) / len(new_marks), 2)
print(f"Updated Average    : {updated_avg}  (across {len(new_marks)} subjects)")


# ============================================================
# TASK 3 — Class Performance Summary  (7 marks)
# ============================================================

print("\n" + "=" * 55)
print("  TASK 3 — Class Performance Summary")
print("=" * 55)

class_data = [
    ("Ayesha Sharma", [88, 72, 95, 60, 78]),
    ("Rohit Verma",   [55, 68, 49, 72, 61]),
    ("Priya Nair",    [91, 85, 88, 94, 79]),
    ("Karan Mehta",   [40, 55, 38, 62, 50]),
    ("Sneha Pillai",  [75, 80, 70, 68, 85]),
]

# 1. Compute average (rounded to 2 dp) and result status for each student
results = []
for name, marks_list in class_data:
    avg    = round(sum(marks_list) / len(marks_list), 2)
    status = "Pass" if avg >= 60 else "Fail"
    results.append((name, avg, status))

# 2. Print the formatted class report table
print(f"\n{'Name':<16} | {'Average':>7} | Status")
print("-" * 38)
for name, avg, status in results:
    print(f"{name:<16} | {avg:>7.2f} | {status}")

# 3. Summary statistics after the table
pass_count = sum(1 for _, _, s in results if s == "Pass")
fail_count = sum(1 for _, _, s in results if s == "Fail")
topper     = max(results, key=lambda x: x[1])
class_avg  = round(sum(a for _, a, _ in results) / len(results), 2)

print(f"\nStudents who Passed : {pass_count}")
print(f"Students who Failed : {fail_count}")
print(f"Class Topper        : {topper[0]} (avg {topper[1]})")
print(f"Class Average       : {class_avg}")


# ============================================================
# TASK 4 — String Manipulation Utility  (5 marks)
# ============================================================

print("\n" + "=" * 55)
print("  TASK 4 — String Manipulation Utility")
print("=" * 55)

essay = ("  python is a versatile language. it supports object oriented, "
         "functional, and procedural programming. python is widely used "
         "in data science and machine learning.  ")

# Step 1: Strip leading/trailing whitespace — store as clean_essay
#         All subsequent steps use clean_essay (NOT the original essay)
clean_essay = essay.strip()
print(f"\nStep 1 — Stripped Essay:")
print(f"  {clean_essay}")

# Step 2: Convert clean_essay to Title Case and print
print(f"\nStep 2 — Title Case:")
print(f"  {clean_essay.title()}")

# Step 3: Count occurrences of "python" (case-insensitive)
# clean_essay is already lowercase after step 1, so .count("python") works directly
python_count = clean_essay.count("python")
print(f"\nStep 3 — 'python' appears {python_count} time(s) in the essay.")

# Step 4: Replace every "python" in clean_essay with "Python 🐍"
# clean_essay is lowercase so .replace("python", ...) catches every occurrence
replaced_essay = clean_essay.replace("python", "Python 🐍")
print(f"\nStep 4 — After Replacing 'python' with 'Python 🐍':")
print(f"  {replaced_essay}")

# Step 5: Split clean_essay into individual sentences on ". "
# (period followed by a space)
sentences = clean_essay.split(". ")
print(f"\nStep 5 — Sentences after split on '. ':")
for s in sentences:
    print(f"  → {s}")

# Step 6: Print numbered sentences; add "." at the end if not already present
print(f"\nStep 6 — Numbered Sentences:")
for i, sentence in enumerate(sentences, start=1):
    sentence = sentence.strip()
    if not sentence.endswith("."):
        sentence += "."
    print(f"  {i}. {sentence}")

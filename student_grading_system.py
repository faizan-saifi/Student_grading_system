import pandas as pd
import matplotlib.pyplot as plt

# 1️⃣ Input from user inform of  CSV file 
input_file = input("Enter CSV file name (with extension, e.g., students.csv): ")

# Read CSV (comma or tab separated)
df = pd.read_csv(input_file, sep=None, engine="python")

# Detect subjects (all except first column)
subjects = df.columns[1:]

# Total & Percentage
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / len(subjects)

# Pass / Fail
df["Status"] = df[subjects].apply(lambda x: "Pass" if (x >= 33).all() else "Fail", axis=1)

# Grade function
def grade(p):
    if p >= 90: return "A+"
    if p >= 80: return "A"
    if p >= 70: return "B"
    if p >= 60: return "C"
    if p >= 50: return "D"
    return "F"

df["Grade"] = df["Percentage"].apply(grade)

# 2️⃣ Show result
print("\nSTUDENT RESULT\n")
print(df)

# 3️⃣ Output CSV file
output_file = f"output_{input_file}"
df.to_csv(output_file, index=False)
print(f"\n✅ Output saved as {output_file}")

# 4️⃣ Overall graph
plt.bar(df[df.columns[0]], df["Percentage"])
plt.xlabel("Students")
plt.ylabel("Percentage")
plt.title("Overall Result")
plt.savefig(f"graph_{input_file.replace('.csv', '')}.png")
plt.show()
print(f"📊 Graph saved as graph_{input_file.replace('.csv', '')}.png")

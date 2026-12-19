
# Unit 4 - Q4.2
# CSV to JSON, XML and HTML

import csv
import json
import xml.etree.ElementTree as ET
from statistics import mean

# Creating CSV file
students = [
    ["ID", "Name", "Branch", "Score", "Status"],
    [1, "Rahul", "CSE", 85, "Pass"],
    [2, "Aman", "IT", 70, "Pass"],
    [3, "Riya", "CSE", 95, "Pass"],
    [4, "Neha", "ECE", 45, "Fail"],
    [5, "Karan", "IT", 80, "Pass"],
    [6, "Priya", "CSE", 90, "Pass"],
    [7, "Ravi", "ECE", 55, "Fail"],
    [8, "Simran", "IT", 75, "Pass"],
    [9, "Arjun", "CSE", 88, "Pass"],
    [10, "Anu", "ECE", 65, "Pass"]
]

with open("students.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerows(students)

# Reading CSV file
with open("students.csv", "r") as file:
    reader = csv.DictReader(file)
    data = list(reader)

# Calculate statistics
scores = [int(row["Score"]) for row in data]

print("Total Students:", len(scores))
print("Average:", mean(scores))
print("Minimum:", min(scores))
print("Maximum:", max(scores))

# Group-wise count
for branch in set(row["Branch"] for row in data):
    count = sum(1 for row in data if row["Branch"] == branch)
    print(branch, "Count:", count)

# Filter students with score >= 60
filtered = [
    row for row in data
    if int(row["Score"]) >= 60
]

print("\nFiltered Students:")
for row in filtered:
    print(row)

# Export JSON
with open("students.json", "w") as file:
    json.dump(filtered, file, indent=4)

# Export XML
root = ET.Element("Students")

for row in filtered:
    student = ET.SubElement(root, "Student")

    for key, value in row.items():
        ET.SubElement(student, key).text = str(value)

tree = ET.ElementTree(root)
tree.write("students.xml", encoding="unicode")

# Export HTML
html = """
<html>
<head><title>Student Report</title></head>
<body>
<h2>Student Records</h2>
<table border="1">
<tr><th>ID</th><th>Name</th><th>Branch</th>
<th>Score</th><th>Status</th></tr>
"""

for row in filtered:
    html += "<tr>"
    for key in ["ID", "Name", "Branch", "Score", "Status"]:
        html += "<td>" + row[key] + "</td>"
    html += "</tr>"

html += "</table></body></html>"

with open("students.html", "w") as file:
    file.write(html)

print("\nCSV, JSON, XML and HTML files created successfully!")



# Unit 4 - Q4.1
# Multi-File Log Analyzer

from collections import Counter
from datetime import datetime

# Creating sample log file
logs = [
    "INFO Server started",
    "WARNING Low memory",
    "ERROR File not found",
    "INFO User logged in",
    "INFO Database connected",
    "WARNING Slow network",
    "ERROR Connection failed",
    "INFO Backup started",
    "INFO Backup completed",
    "WARNING High CPU usage",
    "ERROR Permission denied",
    "INFO User logged out",
    "INFO Server running",
    "WARNING Disk space low",
    "ERROR Server timeout",
    "INFO New user added",
    "INFO Email sent",
    "WARNING System busy",
    "ERROR Database error",
    "INFO Server stopped"
]

# Write mode
with open("server.log", "w") as file:
    for log in logs:
        file.write(log + "\n")

# Read mode
with open("server.log", "r") as file:
    data = file.read()

lines = data.splitlines()

# Counting words
words = data.lower().split()

# Count severity levels
info = warning = error = 0

for line in lines:
    if "INFO" in line:
        info += 1
    elif "WARNING" in line:
        warning += 1
    elif "ERROR" in line:
        error += 1

# Top 5 frequent words
counter = Counter(words)
top_words = counter.most_common(5)

# Creating report
report = open("report.txt", "w")

report.write("SERVER LOG REPORT\n")
report.write("Total Lines: " + str(len(lines)) + "\n")
report.write("Total Words: " + str(len(words)) + "\n")
report.write("Total Characters: " + str(len(data)) + "\n")
report.write("INFO: " + str(info) + "\n")
report.write("WARNING: " + str(warning) + "\n")
report.write("ERROR: " + str(error) + "\n")
report.write("Top 5 Words: " + str(top_words))

report.close()

# Append mode
with open("audit.txt", "a") as file:
    file.write("Executed at: " + str(datetime.now()) + "\n")

print("Total Lines:", len(lines))
print("Total Words:", len(words))
print("Total Characters:", len(data))
print("INFO:", info)
print("WARNING:", warning)
print("ERROR:", error)
print("Top 5 Words:", top_words)

print("Report generated successfully!")

import re
from collections import Counter
from datetime import datetime

# 1. Create sample server log
logs = [
    "2026-12-20 09:00:00 INFO Server started successfully",
    "2026-12-20 09:01:00 INFO User logged in",
    "2026-12-20 09:02:00 WARNING High memory usage",
    "2026-12-20 09:03:00 ERROR Database connection failed",
    "2026-12-20 09:04:00 INFO Request processed",
    "2026-12-20 09:05:00 INFO User logged out",
    "2026-12-20 09:06:00 WARNING Disk space is low",
    "2026-12-20 09:07:00 ERROR File not found",
    "2026-12-20 09:08:00 INFO Server running normally",
    "2026-12-20 09:09:00 INFO Request received",
    "2026-12-20 09:10:00 WARNING Slow network detected",
    "2026-12-20 09:11:00 ERROR Server timeout occurred",
    "2026-12-20 09:12:00 INFO Database connected",
    "2026-12-20 09:13:00 INFO User logged in",
    "2026-12-20 09:14:00 ERROR Login failed",
    "2026-12-20 09:15:00 WARNING CPU usage is high",
    "2026-12-20 09:16:00 INFO Backup completed",
    "2026-12-20 09:17:00 ERROR Database error occurred",
    "2026-12-20 09:18:00 INFO Server running",
    "2026-12-20 09:19:00 WARNING Memory usage is high"
]

# 2. Write logs into server.log
with open("server.log", "w") as f:
    f.write("\n".join(logs))

# 3. Read and analyze log file
with open("server.log", "r") as f:
    data = f.read()

lines = data.splitlines()
words = re.findall(r'\b[a-zA-Z]+\b', data.lower())

# 4. Count statistics
total_lines = len(lines)
total_words = len(words)
total_chars = len(data)

severity = Counter(
    re.findall(r'\b(INFO|WARNING|ERROR)\b', data)
)

top_words = Counter(words).most_common(5)

# 5. Generate report
report = f"""
       SERVER LOG ANALYSIS REPORT

Total Lines      : {total_lines}
Total Words      : {total_words}
Total Characters : {total_chars}

Severity Count:
INFO    : {severity['INFO']}
WARNING : {severity['WARNING']}
ERROR   : {severity['ERROR']}

Top 5 Frequent Words:
"""

for word, count in top_words:
    report += f"{word} : {count}\n"

with open("report.txt", "w") as f:
    f.write(report)

# 6. Append execution timestamp
with open("audit.txt", "a") as f:
    f.write("Executed at: " +
            datetime.now().strftime("%Y-%m-%d %H:%M:%S") + "\n")

# 7. Display report
print(report)
print("Report saved successfully!")
print("Audit log updated successfully!")
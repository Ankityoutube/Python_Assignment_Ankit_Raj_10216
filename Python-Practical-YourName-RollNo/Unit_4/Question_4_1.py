# Name: Ankit Raj
# ERP: RU-25-10216
# Unit: 4
# Question Number: 4.1

from collections import Counter
from datetime import datetime
from pathlib import Path
import re

folder = Path(__file__).parent
log_path = folder / "server.log"
report_path = folder / "report.txt"
audit_path = folder / "audit.txt"

sample_logs = [
    "2026-12-01 09:00:00 INFO Server started successfully",
    "2026-12-01 09:02:10 INFO User login successful",
    "2026-12-01 09:03:15 WARNING High memory usage detected",
    "2026-12-01 09:05:20 ERROR Database connection failed",
    "2026-12-01 09:06:30 INFO Retrying database connection",
    "2026-12-01 09:07:40 INFO Database connection restored",
    "2026-12-01 09:10:00 WARNING Disk space is low",
    "2026-12-01 09:12:10 INFO Backup process started",
    "2026-12-01 09:15:20 INFO Backup process completed",
    "2026-12-01 09:18:30 ERROR Invalid request received",
    "2026-12-01 09:20:00 INFO Request processed successfully",
    "2026-12-01 09:22:10 WARNING Slow response detected",
    "2026-12-01 09:25:20 INFO Cache refreshed",
    "2026-12-01 09:28:30 INFO User logout successful",
    "2026-12-01 09:30:00 ERROR File not found",
    "2026-12-01 09:32:10 INFO New session created",
    "2026-12-01 09:35:20 WARNING CPU usage is high",
    "2026-12-01 09:38:30 INFO Health check passed",
    "2026-12-01 09:40:00 INFO Server running normally",
    "2026-12-01 09:42:10 ERROR Service timeout occurred"
]

with open(log_path, "w", encoding="utf-8") as file:
    file.write("\n".join(sample_logs) + "\n")

with open(log_path, "r", encoding="utf-8") as file:
    lines = file.readlines()

severity_counts = {"INFO": 0, "WARNING": 0, "ERROR": 0}
word_counter = Counter()
character_count = 0

for line in lines:
    character_count += len(line)
    match = re.search(r"\b(INFO|WARNING|ERROR)\b", line)
    if match:
        severity_counts[match.group(1)] += 1
    word_counter.update(re.findall(r"\b[a-zA-Z]+\b", line.lower()))

total_words = sum(len(line.split()) for line in lines)
top_words = word_counter.most_common(5)

report = [
    "SERVER LOG ANALYSIS REPORT",
    "=" * 30,
    f"Total lines: {len(lines)}",
    f"Total words: {total_words}",
    f"Total characters: {character_count}",
    "",
    "Severity counts:"
]
for severity, count in severity_counts.items():
    report.append(f"{severity}: {count}")

report.extend(["", "Top 5 frequent words:"])
for word, count in top_words:
    report.append(f"{word}: {count}")

with open(report_path, "w", encoding="utf-8") as file:
    file.write("\n".join(report) + "\n")

with open(audit_path, "a", encoding="utf-8") as file:
    file.write(f"Report generated at {datetime.now().isoformat(timespec='seconds')}\n")

print("\n".join(report))
print(f"\nFiles created: {log_path.name}, {report_path.name}, {audit_path.name}")

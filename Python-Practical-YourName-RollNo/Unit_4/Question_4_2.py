# Name: Ankit Raj
# ERP: RU-25-10216
# Unit: 4
# Question Number: 4.2

import csv
import json
import statistics
import xml.etree.ElementTree as ET
from html import escape
from pathlib import Path

folder = Path(__file__).parent
csv_file = folder / "students.csv"
json_file = folder / "cleaned_students.json"
xml_file = folder / "cleaned_students.xml"
html_file = folder / "student_report.html"

sample_records = [
    {"ID": 1, "Name": "Aarav", "Branch": "CSE", "Score": 88, "Status": "Pass"},
    {"ID": 2, "Name": "Diya", "Branch": "ECE", "Score": 76, "Status": "Pass"},
    {"ID": 3, "Name": "Kabir", "Branch": "CSE", "Score": 92, "Status": "Pass"},
    {"ID": 4, "Name": "Meera", "Branch": "IT", "Score": 67, "Status": "Pass"},
    {"ID": 5, "Name": "Arjun", "Branch": "ECE", "Score": 54, "Status": "Pass"},
    {"ID": 6, "Name": "Sara", "Branch": "CSE", "Score": 39, "Status": "Fail"},
    {"ID": 7, "Name": "Ishaan", "Branch": "IT", "Score": 81, "Status": "Pass"},
    {"ID": 8, "Name": "Anaya", "Branch": "ECE", "Score": 73, "Status": "Pass"},
    {"ID": 9, "Name": "Reyansh", "Branch": "CSE", "Score": 95, "Status": "Pass"},
    {"ID": 10, "Name": "Tara", "Branch": "IT", "Score": 61, "Status": "Pass"}
]

with open(csv_file, "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=["ID", "Name", "Branch", "Score", "Status"])
    writer.writeheader()
    writer.writerows(sample_records)

with open(csv_file, "r", newline="", encoding="utf-8") as file:
    records = list(csv.DictReader(file))

for record in records:
    record["ID"] = int(record["ID"])
    record["Score"] = float(record["Score"])

scores = [record["Score"] for record in records]
group_stats = {}
for branch in sorted({record["Branch"] for record in records}):
    branch_scores = [r["Score"] for r in records if r["Branch"] == branch]
    group_stats[branch] = {
        "count": len(branch_scores),
        "mean": round(statistics.mean(branch_scores), 2),
        "min": min(branch_scores),
        "max": max(branch_scores)
    }

threshold = 60
filtered = [record for record in records if record["Score"] >= threshold]

with open(json_file, "w", encoding="utf-8") as file:
    json.dump({"threshold": threshold, "statistics_by_branch": group_stats,
               "records": filtered}, file, indent=4)

root = ET.Element("Students")
root.set("threshold", str(threshold))
for record in filtered:
    student = ET.SubElement(root, "Student")
    for key, value in record.items():
        ET.SubElement(student, key).text = str(value)
ET.ElementTree(root).write(xml_file, encoding="utf-8", xml_declaration=True)

table_rows = "\n".join(
    "<tr>" + "".join(f"<td>{escape(str(value))}</td>" for value in record.values()) + "</tr>"
    for record in filtered
)
html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Student ETL Report</title>
<style>
body {{ font-family: Arial, sans-serif; margin: 30px; background: #f4f6f8; }}
h1 {{ color: #17365d; }}
table {{ border-collapse: collapse; width: 100%; background: white; }}
th, td {{ border: 1px solid #bbb; padding: 10px; text-align: left; }}
th {{ background: #17365d; color: white; }}
tr:nth-child(even) {{ background: #eef2f7; }}
</style>
</head>
<body>
<h1>Cleaned Student Records</h1>
<p>Records with score at least {threshold}: {len(filtered)}</p>
<table>
<tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr>
{table_rows}
</table>
</body>
</html>"""

with open(html_file, "w", encoding="utf-8") as file:
    file.write(html_content)

print("CSV input created:", csv_file.name)
print("Total records:", len(records))
print("Overall mean score:", round(statistics.mean(scores), 2))
print("Minimum score:", min(scores))
print("Maximum score:", max(scores))
print("Statistics by branch:", json.dumps(group_stats, indent=2))
print("Records meeting threshold:", len(filtered))
print("Created:", json_file.name, xml_file.name, html_file.name)

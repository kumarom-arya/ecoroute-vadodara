import re

with open('e:/ecoroute-vadodara/build_full_major_report.py', 'r', encoding='utf-8') as f:
    text = f.read()

# Replace any accidental {binId} with {{binId}}
text = text.replace('{binId}', '{{binId}}')

with open('e:/ecoroute-vadodara/build_full_major_report.py', 'w', encoding='utf-8') as f:
    f.write(text)

print("Replaced {binId} with {{binId}}")

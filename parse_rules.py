import re
import json

# Load the raw text file
with open("extracted.txt", "r", encoding="utf-8") as file:
    text = file.read()

# Normalize extra whitespace
text = re.sub(r"\s{2,}", " ", text)

# Pattern to extract rule entries: title, code, and description
pattern = r'\d+\.\s+(.*?)--\(([a-zA-Z0-9)(]+)\)\.\s+(.*?)?(?=\n\d+\.\s+|\Z)'

# Search using the pattern across multiple lines
matches = re.findall(pattern, text, re.DOTALL | re.MULTILINE)

print(f"Found {len(matches)} rules")

# Structure the extracted data
rules = []
for title, code, description in matches:
    rules.append({
        "category": f"({code.strip()})",
        "title": title.strip(),
        "description": description.strip()
    })

# Save the structured rules to a JSON file
with open("categories.json", "w", encoding="utf-8") as f:
    json.dump(rules, f, indent=2)

print("Rules saved to categories.json")

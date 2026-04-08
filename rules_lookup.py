import json

# Load parsed rules
with open("categories.json", "r") as f:
    rules = json.load(f)

def find_rule_by_category(code):
    for rule in rules:
        if rule["category"].lower() == code.lower():
            return rule
    return None

def search_rules_by_keyword(keyword):
    results = []
    for rule in rules:
        if keyword.lower() in rule["description"].lower() or keyword.lower() in rule["title"].lower():
            results.append(rule)
    return results

if __name__ == "__main__":
    result = find_rule_by_category("(c)(3)(C)")
    print("\n🔍 Rule by category:")
    print(json.dumps(result, indent=2))

    keyword_results = search_rules_by_keyword("STEM")
    print("\n🔍 Rules matching keyword 'STEM':")
    for r in keyword_results:
        print(f"- {r['category']}: {r['title']}")

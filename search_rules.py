import json
import os
from llm_utils import ask_ollama

CATEGORIES_FILE = 'categories.json'

def load_rules():
    """
    Load rules from the categories.json file.
    Returns a list of rule dictionaries.
    """
    if not os.path.exists(CATEGORIES_FILE):
        print(f"Error: {CATEGORIES_FILE} not found.")
        return []

    with open(CATEGORIES_FILE, 'r', encoding='utf-8') as f:
        return json.load(f)

def search_rules(rules, keyword):
    """
    Search for rules that match the provided keyword in their title or details.
    """
    keyword_lower = keyword.lower()
    return [
        rule for rule in rules
        if keyword_lower in rule['title'].lower() or keyword_lower in rule['details'].lower()
    ]

def main():
    print("Immigration Rule Assistant")
    print("Type a keyword or question (e.g. 'STEM', 'student', 'refugee')")
    print("Type 'exit' to quit.\n")

    rules = load_rules()
    if not rules:
        return

    while True:
        query = input("Enter your search: ").strip()
        if query.lower() == 'exit':
            print("Exiting assistant.")
            break

        matched_rules = search_rules(rules, query)

        if not matched_rules:
            print("No rules found for your query.\n")
            continue

        # Combine relevant rule data into a readable context
        context = "\n\n".join(
            [f"Rule {i+1}: {r['title']}\nCategory: {r['category']}\nDetails: {r['details']}" 
             for i, r in enumerate(matched_rules)]
        )

        print("\nSending related rules to language model for response...\n")

        # Query the language model
        response = ask_ollama(query, context=context)
        print("Response:\n")
        print(response)
        print("\n" + "-"*60 + "\n")

if __name__ == "__main__":
    main()

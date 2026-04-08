Furlimport streamlit as st
import json

# Load rules once when the app starts
@st.cache_data
def load_rules():
    try:
        with open("categories.json", "r") as f:
            return json.load(f)
    except FileNotFoundError:
        st.error("Error: categories.json not found.")
        return []

rules = load_rules()

def find_rule_by_category(code):
    for rule in rules:
        if rule["category"].lower() == code.lower():
            return rule
    return None

def search_rules_by_keyword(keyword):
    results = []
    keyword = keyword.lower()
    for rule in rules:
        if keyword in rule["title"].lower() or keyword in rule["description"].lower():
            results.append(rule)
    return results

# ---------- Streamlit UI ----------
st.set_page_config(page_title="Immigration Rule Assistant", layout="centered")

st.title("Immigration Rule Assistant")

# Input mode: keyword or category
mode = st.radio("Search type:", ["Keyword", "Category Code"])

if mode == "Keyword":
    keyword = st.text_input("Enter a keyword (e.g., student, refugee, STEM):")
    if keyword:
        results = search_rules_by_keyword(keyword)
        if results:
            st.success(f"Found {len(results)} matching rule(s).")
            for r in results:
                st.markdown(f"**{r['title']}**  \nCategory: `{r['category']}`")
                st.write(r['description'])
                st.divider()
        else:
            st.warning("No matching rules found.")

else:
    code = st.text_input("Enter category code (e.g., (c)(3)(C)):")
    if code:
        result = find_rule_by_category(code)
        if result:
            st.success("Rule found:")
            st.markdown(f"**{result['title']}**  \nCategory: `{result['category']}`")
            st.write(result['description'])
        else:
            st.warning("No rule found for that category.")

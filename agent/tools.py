import json
import re
from agent.retriever import retrieve_docs


# ---------------- LOAD TABLES ----------------
tables = []

try:
    tables = json.load(open("../data/tables.json"))
except:
    tables = []


# ---------------- VERIFICATION TOOL ----------------
def verification_tool(question):

    docs = retrieve_docs(question, k=20)

    question_words = set(question.lower().split())

    best_score = 0
    best_result = None

    for d in docs:

        text = d["text"]
        page = d["page"]

        if not text:
            continue

        text_lower = text.lower()

        # ignore references
        if "available at:" in text_lower or "http" in text_lower:
            continue

        score = 0

        # keyword overlap scoring
        for word in question_words:
            if word in text_lower:
                score += 2

        # boost relevant sector terms
        relevance_terms = [
            "cyber",
            "security",
            "employment",
            "firms",
            "revenue",
            "value added",
            "sector"
        ]

        for term in relevance_terms:
            if term in text_lower:
                score += 3

        # extract numbers
        numbers = re.findall(r"\d[\d,]*", text)

        clean_numbers = []

        for n in numbers:
            try:
                num = int(n.replace(",", ""))

                # ignore common year numbers
                if 1900 <= num <= 2100:
                    continue

                clean_numbers.append(num)

            except:
                pass

        if clean_numbers:
            score += 3

        if score > best_score:

            best_score = score

            best_result = {
                "numbers": clean_numbers,
                "text": text.strip(),
                "page": page
            }

    return best_result


# ---------------- TABLE TOOL ----------------
def table_tool(question):

    q = question.lower()

    for table in tables:

        table_text = str(table["data"]).lower()

        if any(word in table_text for word in q.split()):

            return {
                "data": table["data"],
                "page": table["page"]
            }

    if tables:
        return tables[0]

    return None


# ---------------- CAGR TOOL ----------------
def calculate_cagr(start, end, years):

    if start <= 0 or years <= 0:
        return None

    result = (end / start) ** (1 / years) - 1

    return round(result * 100, 2)
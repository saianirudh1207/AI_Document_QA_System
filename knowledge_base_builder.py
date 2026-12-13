
import json
import os
import re

INPUT_FILE = "knowledge_base/extracted_data.json"
OUTPUT_FILE = "knowledge_base/knowledge_base.json"


def build_knowledge_base():

    if not os.path.exists(INPUT_FILE):
        print("Extracted data not found!")
        print("Run document_processor.py first.")
        return

    with open(INPUT_FILE, "r", encoding="utf-8") as file:
        pages = json.load(file)

    knowledge_base = {
        "document": "MSRUAS Examination Regulations 2023",
        "facts": [],
        "entities": [],
        "relationships": [],
        "rules": []
    }

    # Keywords for identifying useful information
    topics = {
        "Eligibility": ["eligibility", "attendance", "minimum ce"],
        "Admission Ticket": ["admission ticket"],
        "Examination": ["examination", "exam"],
        "Registration": ["registration", "re-sit"],
        "Results": ["results", "valuation"],
        "Grading": ["sgpa", "cgpa", "grading"],
        "Malpractice": ["malpractice", "misconduct"],
        "Grievance": ["grievance", "re-totaling"]
    }

    # Extract information page by page
    for page in pages:

        page_number = page["page_number"]
        content = page["content"]

        sentences = re.split(r'(?<=[.!?])\s+|\n+', content)

        for sentence in sentences:

            sentence = sentence.strip()

            if len(sentence) < 25:
                continue

            sentence_lower = sentence.lower()

            for topic, keywords in topics.items():

                matched = [
                    word for word in keywords
                    if word in sentence_lower
                ]

                if matched:

                    knowledge_base["facts"].append({
                        "id": len(knowledge_base["facts"]) + 1,
                        "topic": topic,
                        "content": sentence,
                        "keywords": matched,
                        "page": page_number
                    })

    # Create topic entities
    knowledge_base["entities"] = [
        {"entity_id": i + 1, "name": topic}
        for i, topic in enumerate(topics.keys())
    ]

    # Create topic relationships
    knowledge_base["relationships"] = [
        {
            "from": "MSRUAS Examination Regulations",
            "relation": "contains",
            "to": topic
        }
        for topic in topics.keys()
    ]

    # Add basic reasoning rules
    knowledge_base["rules"] = [
        {
            "rule_id": 1,
            "condition": "question contains eligibility",
            "action": "search Eligibility facts"
        },
        {
            "rule_id": 2,
            "condition": "question contains grading",
            "action": "search Grading facts"
        },
        {
            "rule_id": 3,
            "condition": "question contains admission ticket",
            "action": "search Admission Ticket facts"
        }
    ]

    os.makedirs("knowledge_base", exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(
            knowledge_base,
            file,
            indent=4,
            ensure_ascii=False
        )

    print("Knowledge Base created successfully!")
    print("Total facts:", len(knowledge_base["facts"]))
    print("Total entities:", len(knowledge_base["entities"]))
    print("Total relationships:",
          len(knowledge_base["relationships"]))
    print("Total rules:", len(knowledge_base["rules"]))
    print("Saved at:", OUTPUT_FILE)


if __name__ == "__main__":
    build_knowledge_base()

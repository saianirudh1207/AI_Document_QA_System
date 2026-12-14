
import json
import re
from pathlib import Path


# =========================================================
# 1. FILE PATH
# =========================================================

BASE_DIR = Path(__file__).resolve().parent

EXTRACTED_DATA_PATH = (
    BASE_DIR / "knowledge_base" / "extracted_data.json"
)


# =========================================================
# 2. LOAD EXTRACTED DOCUMENT DATA
# =========================================================

def load_document():

    if not EXTRACTED_DATA_PATH.exists():
        print("Error: extracted_data.json not found.")
        return []

    try:

        with open(
            EXTRACTED_DATA_PATH,
            "r",
            encoding="utf-8"
        ) as file:

            data = json.load(file)

        if isinstance(data, list):
            return data

        if isinstance(data, dict):

            if isinstance(data.get("pages"), list):
                return data["pages"]

            if isinstance(data.get("data"), list):
                return data["data"]

        return []

    except (json.JSONDecodeError, OSError) as error:

        print("Error loading document:", error)
        return []


# =========================================================
# 3. TEXT CLEANING
# =========================================================

def clean_text(text):

    text = str(text)

    text = text.replace("\n", " ")
    text = text.replace("\t", " ")

    text = re.sub(r"\s+", " ", text)

    return text.strip()


def normalize_text(text):

    text = clean_text(text).lower()

    text = re.sub(
        r"[^a-z0-9\s-]",
        " ",
        text
    )

    text = re.sub(r"\s+", " ", text)

    return text.strip()


# =========================================================
# 4. QUESTION KEYWORD ALIASES
# =========================================================

ALIASES = {

    "code of conduct": [
        "code of conduct",
        "conduct norms",
        "norms of conduct"
    ],

    "code number": [
        "code number",
        "coding number",
        "answer script code",
        "answer script number"
    ],

    "course": [
        "what is a course",
        "define course",
        "meaning of course",
        "course means"
    ],

    "entire examination": [
        "entire examination",
        "current examination",
        "series of examinations"
    ],

    "errant examinee": [
        "errant examinee",
        "errant candidate",
        "candidate caught in malpractice"
    ],

    "examination centre": [
        "examination centre",
        "examination center",
        "exam centre",
        "exam center"
    ],

    "examination fee": [
        "examination fee",
        "exam fee",
        "fee for examination"
    ],

    "examination room": [
        "examination room",
        "exam room",
        "room used for examination"
    ],

    "elmec": [
        "elmec",
        "examination lapses and malpractice enquiry committee",
        "malpractice enquiry committee",
        "malpractice inquiry committee"
    ],

    "examinee": [
        "examinee",
        "meaning of examinee",
        "who is an examinee"
    ],

    "examiners": [
        "examiners",
        "who are examiners",
        "meaning of examiners"
    ],

    "fine": [
        "fine",
        "examination fine",
        "monetary penalty"
    ],

    "internal assessment": [
        "internal assessment",
        "continuous evaluation assessment"
    ],

    "late fee": [
        "late fee",
        "fee for late submission"
    ],

    "malpractice": [
        "malpractice",
        "unfair means",
        "examination malpractice"
    ],

    "misconduct": [
        "misconduct",
        "unacceptable behaviour",
        "unacceptable behavior"
    ],

    "panel of examiners": [
        "panel of examiners",
        "poe",
        "examiner panel"
    ],

    "paper setter": [
        "paper setter",
        "question paper setter",
        "who sets question paper"
    ],

    "photocopy of answer script": [
        "photocopy of answer script",
        "answer script photocopy",
        "copy of answer script"
    ],

    "programme": [
        "programme",
        "program",
        "what is a programme",
        "define programme"
    ],

    "question paper moderation": [
        "question paper moderation",
        "moderation of question paper"
    ],

    "regular candidate": [
        "regular candidate",
        "who is a regular candidate"
    ],

    "re-sit": [
        "re-sit",
        "resit",
        "re sit"
    ],

    "re-registration": [
        "re-registration",
        "reregistration",
        "re registration"
    ],

    "re-totaling": [
        "re-totaling",
        "retotaling",
        "re totaling"
    ],

    "reviewer": [
        "reviewer",
        "third examiner"
    ],

    "candidate": [
        "candidate",
        "who is a candidate"
    ],

    "answer script": [
        "answer script",
        "answer booklet"
    ],

    "academic year": [
        "academic year",
        "meaning of academic year"
    ],

    "board of examinations": [
        "board of examinations",
        "boe"
    ],

    "board of studies": [
        "board of studies",
        "bos"
    ],

    "chief superintendent": [
        "chief superintendent",
        "meaning of chief superintendent"
    ],

    "central valuation centre": [
        "central valuation centre",
        "central valuation center",
        "valuation centre"
    ],

}


# =========================================================
# 5. DEFINITION ANSWERS FROM THE PDF
# =========================================================

DEFINITIONS = {

    "code of conduct": {
        "answer": (
            "Code of Conduct means the norms to be followed "
            "in conducting oneself in the context of the "
            "functions/duties assigned to an individual "
            "(e.g. Examiners, Superintendents, any staff "
            "members assigned with the examination related work)."
        ),
        "page": 8
    },

    "code number": {
        "answer": (
            "Code Number means a number printed on each "
            "completed Answer-Script, at the end of an "
            "examination, to mask the identity of the "
            "examinee/candidate to prevent any possible bias "
            "and malpractice in the valuation process."
        ),
        "page": 8
    },

    "course": {
        "answer": (
            "Course means a specific paper in a particular "
            "subject of study either in a theory examination "
            "or a practical examination during an academic "
            "period such as a semester/year. A set of several "
            "Courses constitutes a Programme."
        ),
        "page": 8
    },

    "entire examination": {
        "answer": (
            "Entire Examination means the series of examinations, "
            "normally held at the end of an academic period, "
            "such as a semester/academic year and includes all "
            "the papers whether theory, practical and/or "
            "viva-voce examinations, as applicable. When used "
            "in the context of the present examination, it is "
            "referred to as Current Examination."
        ),
        "page": 8
    },

    "errant examinee": {
        "answer": (
            "Errant Examinee means an examinee who has been "
            "caught in an act of misconduct, use of unfair-means "
            "to help himself/herself in an examination, or, "
            "indulging in a malpractice, during the conduct of "
            "an examination and is booked for such an event."
        ),
        "page": 8
    },

    "examination centre": {
        "answer": (
            "Examination Centre means any premises, designated "
            "as such, and comprising examination rooms, "
            "examination offices and other facilities including "
            "areas where drinking water is placed and restrooms, "
            "etc. during the conduct of an Examination."
        ),
        "page": 8
    },

    "examination fee": {
        "answer": (
            "Examination Fee means the fee, payable by examinees, "
            "for registering and securing admission to appear "
            "for one or more examinations and includes the fee "
            "payable for the Grade Cards as prescribed by the "
            "University from time to time."
        ),
        "page": 8
    },

    "examination room": {
        "answer": (
            "Examination Room includes any room, hall, "
            "laboratory, workshop, clinic, or any other premises, "
            "designated as such, and used for conducting "
            "examinations of the University."
        ),
        "page": 8
    },

    "elmec": {
        "answer": (
            "Examination Lapses and Malpractice Enquiry "
            "Committee (ELMEC) means the Committee, constituted "
            "by the Vice-Chancellor, to inquire into incidents "
            "reported before, during or after the conduct of "
            "any Examination matters affecting or having the "
            "potential to affect, the smooth conduct of the "
            "examinations or events of misconduct/malpractice "
            "reported during the conduct of examinations."
        ),
        "page": 8
    },

    "examinee": {
        "answer": (
            "Examinee means a person who presents himself/"
            "herself for an examination or a part thereof to "
            "which he/she has been admitted."
        ),
        "page": 8
    },

    "examiners": {
        "answer": (
            "Examiners mean faculty from within or external "
            "to the University, approved by BOE, and appointed "
            "by the COE, for question paper setting, valuation "
            "of theory papers, practical examination, clinical, "
            "viva-voce, including undergraduate or postgraduate "
            "projects and dissertation by a student or other "
            "form of examinations."
        ),
        "page": 8
    },

    "fine": {
        "answer": (
            "Fine means a sum being a monetary penalty imposed "
            "on an errant candidate for valid reasons such as "
            "misconduct/malpractice or other unacceptable "
            "behavior or acts of omission or commission by "
            "the candidate/student."
        ),
        "page": 9
    },

    "internal assessment": {
        "answer": (
            "Internal Assessment means the assessment based on "
            "Continuous Evaluation (CE) tests and assignments "
            "and any other assessment events to be submitted "
            "by the students during an academic period."
        ),
        "page": 9
    },

    "late fee": {
        "answer": (
            "Late Fee means a sum of money payable by a "
            "candidate to the University because of failure "
            "to meet the deadlines."
        ),
        "page": 9
    },

    "malpractice": {
        "answer": (
            "Malpractice means the indulgence by an examinee "
            "in an unacceptable act either before, during or "
            "after an examination, including the use of "
            "unfair-means during an examination involving "
            "the candidate, and may involve one or more "
            "examiners and/or faculty members or staff."
        ),
        "page": 9
    },

    "misconduct": {
        "answer": (
            "Misconduct means behavior considered unacceptable "
            "and not conforming to approved norms of behavior "
            "by a candidate. It may include disobeying "
            "instructions, insolent or violent behavior, "
            "and causing hindrance to the duties of staff "
            "on examination duty."
        ),
        "page": 9
    },

    "panel of examiners": {
        "answer": (
            "Panel of Examiners (POE) means a pool of all "
            "available examiners from the University and "
            "other external institutions who are enrolled "
            "by the Board of Studies."
        ),
        "page": 9
    },

    "paper setter": {
        "answer": (
            "Paper Setter means a person, approved by the BOE "
            "and drawn from among the Panel of Examiners or "
            "otherwise appointed with the approval of the "
            "Vice-Chancellor, appointed by the Controller of "
            "Examinations for setting the question paper."
        ),
        "page": 9
    },

    "photocopy of answer script": {
        "answer": (
            "Photocopy of Answer Script means a reprographic "
            "reproduction of the original Answer Script used "
            "for answering the questions by the student "
            "in the examination."
        ),
        "page": 9
    },

    "programme": {
        "answer": (
            "Programme means either Undergraduate, "
            "Postgraduate, and PhD Degree and any other type "
            "of programme of study pursued by the students. "
            "A Programme consists of several courses that "
            "need to be studied by the candidate throughout "
            "the Programme."
        ),
        "page": 9
    },

    "question paper moderation": {
        "answer": (
            "Question Paper Moderation means the process of "
            "validating the question papers set by Paper "
            "Setters to ensure conformity with the approved "
            "pattern of examination and compliance with the "
            "corresponding Academic Regulations in force."
        ),
        "page": 9
    },

    "regular candidate": {
        "answer": (
            "Regular Candidate means a student who has joined "
            "a Programme and registered to an odd and/or even "
            "semester or an academic year."
        ),
        "page": 9
    },

    "re-sit": {
        "answer": (
            "Re-Sit means a student who has met all Continuous "
            "Evaluation (CE) requirements as defined under "
            "the Unified Academic Regulations for the "
            "Academic Years from 2022-23."
        ),
        "page": 9
    },

    "re-registration": {
        "answer": (
            "Re-Registration means a student who has not met "
            "the CE requirements of a course and hence is not "
            "eligible to write the Semester End Examination "
            "and is declared fail. The student has to "
            "re-register for the course during the next "
            "opportunity. The CE marks shall not be carried "
            "forward. The student must meet both CE and "
            "SEE/YEE requirements afresh for a pass in that course."
        ),
        "page": 9
    },

    "re-totaling": {
        "answer": (
            "Re-totaling means a verification of valuation "
            "of the written answer script by an independent "
            "examiner, following submission by the candidate "
            "of an appropriate application together with "
            "the corresponding fees fixed for Re-totaling."
        ),
        "page": 9
    },

    "reviewer": {
        "answer": (
            "Reviewer(s) means a Third Examiner(s) who has "
            "or have been appointed by the COE to review "
            "the paper(s) valued by the Examiner(s)."
        ),
        "page": 9
    },

    "candidate": {
        "answer": (
            "Candidate means a person/student who has been "
            "admitted to appear for an examination conducted "
            "by the University."
        ),
        "page": 7
    },

    "answer script": {
        "answer": (
            "Answer Script means the answer-booklet in which "
            "the examinee has attempted or written answers "
            "in response to the questions of the question "
            "paper on the examination day."
        ),
        "page": 7
    },

    "academic year": {
        "answer": (
            "Academic Year means a Calendar Year commencing, "
            "normally, in August and ending in July of the "
            "following year as decided by the Academic Council "
            "and duly notified year on year."
        ),
        "page": 7
    },

    "board of examinations": {
        "answer": (
            "Board of Examinations means the Board constituted "
            "by the Board of Governors for the smooth and fair "
            "conduct of all examinations and to regulate "
            "examination-related matters of the University."
        ),
        "page": 7
    },

    "board of studies": {
        "answer": (
            "Board of Studies is responsible for enrolling "
            "examiners from various institutes into the Panel "
            "of Examiners for each programme."
        ),
        "page": 7
    },

    "chief superintendent": {
        "answer": (
            "Chief Superintendent (CS) means a person appointed "
            "by the Controller of Examinations (COE), with "
            "the approval of the Vice-Chancellor, to be in "
            "overall control and supervision of the Examination "
            "Centre at a Faculty for one or more specified "
            "periods or sessions of the University examination."
        ),
        "page": 7
    },

}


# =========================================================
# 6. SPECIAL EXAMINATION ANSWERS
# =========================================================

SPECIAL_ANSWERS = {

    "eligibility": {
        "answer": (
            "A candidate must fulfill all the criteria defined "
            "for eligibility purposes: attain the minimum "
            "attendance percentage, possess the minimum "
            "Continuous Evaluation (CE) marks in the course, "
            "and pay the fees stipulated in the applicable "
            "Programme Academic Regulations to become eligible "
            "to appear in the University Examination."
        ),
        "page": 25
    },

    "admission ticket": {
        "answer": (
            "All candidates who have registered for a Semester "
            "End Examination and fulfilled all requirements "
            "stipulated in the Academic Regulations of the "
            "corresponding Programme will be issued an Admission "
            "Ticket. It shows the list of courses for which "
            "the student is eligible to appear. Courses for "
            "which the student has not attained eligibility "
            "will not appear on the ticket. Candidates can "
            "download the ticket through the University's "
            "ERP System and must produce their ID card and "
            "Admission Ticket in the examination room."
        ),
        "page": 25
    },

    "supplementary examination": {
        "answer": (
            "Candidates who wish to register for Supplementary/"
            "Summer Semester Examinations under the "
            "Re-Registration (RR) or Re-Sit (RS) category "
            "must register on the RUAS Portal as per the "
            "notification and pay the prescribed fee."
        ),
        "page": 24
    },

    "re sit registration": {
        "answer": (
            "Candidates who wish to take a Re-sit (RS) "
            "examination in certain courses during odd and "
            "even semesters must register on the RUAS Portal "
            "and pay the prescribed fee as per the schedule "
            "notified before the examination."
        ),
        "page": 24
    },

    "examination timetable": {
        "answer": (
            "The University Examination Timetable is prepared "
            "by the Office of the Controller of Examinations "
            "in consultation with the Dean of Faculty and "
            "issued through a notification."
        ),
        "page": 24
    },

    "examination schedule": {
        "answer": (
            "If an examination needs to be rescheduled due "
            "to unforeseen circumstances, the Office of the "
            "Controller of Examinations announces the alternative "
            "dates and arrangements in consultation with the "
            "Dean of the Faculty."
        ),
        "page": 24
    },

    "ce marks attendance": {
        "answer": (
            "The Course Leaders/HODs and Dean of the respective "
            "Faculty finalize the Continuous Evaluation (CE) "
            "marks and attendance at least seven working days "
            "before the commencement of examinations."
        ),
        "page": 25
    },

    "examination results": {
        "answer": (
            "The examination results are processed and "
            "announced on the RUAS Portal after due approval "
            "by the authorities."
        ),
        "page": 9
    },

    "examination entry": {
        "answer": (
            "Candidates are not allowed into the examination "
            "hall after 30 minutes from the commencement "
            "of the examination."
        ),
        "page": 20
    },

    "photocopy request": {
        "answer": (
            "Candidates of programmes of study, except Ph.D., "
            "are eligible to apply for a photocopy of evaluated "
            "theory answer scripts for examinations held during "
            "the current session for which results have been "
            "declared and the grade card is issued. The request "
            "can be made online with payment of the prescribed "
            "fee within seven days of the announcement of "
            "results or publishing of the grade card."
        ),
        "page": 42
    },

    "photocopy delivery": {
        "answer": (
            "The Controller of Examinations will arrange to "
            "provide the photocopy of evaluated theory answer "
            "scripts to candidates within five working days."
        ),
        "page": 42
    },

    "revaluation": {
        "answer": (
            "Re-totaling and Re-valuation are carried out only "
            "for theory papers and not for practical, clinical "
            "or viva-voce examination papers."
        ),
        "page": 42
    },

    "revaluation fee": {
        "answer": (
            "The fee once paid for Re-totaling or Re-valuation "
            "of theory answer scripts will not be refunded."
        ),
        "page": 42
    },

    "examination grievance": {
        "answer": (
            "Examination-related grievances may be represented "
            "to the Office of the Controller of Examinations "
            "with the duly filled form provided as Annexure-2."
        ),
        "page": 42
    },

}


# =========================================================
# 7. IDENTIFY DEFINITION TOPIC
# =========================================================

def identify_definition(question):

    normalized_question = normalize_text(question)

    # First check aliases

    for topic, aliases in ALIASES.items():

        for alias in aliases:

            normalized_alias = normalize_text(alias)

            if normalized_alias and normalized_alias in normalized_question:

                if topic in DEFINITIONS:
                    return topic

    # Direct topic match

    for topic in DEFINITIONS:

        if topic in normalized_question:
            return topic

    return None


# =========================================================
# 8. IDENTIFY SPECIAL QUESTION
# =========================================================

def identify_special_question(question):

    q = normalize_text(question)

    # More specific conditions first

    if (
        "photocopy" in q
        and any(word in q for word in [
            "within",
            "how many days",
            "working days",
            "provided"
        ])
    ):
        return "photocopy delivery"

    if (
        "photocopy" in q
        and any(word in q for word in [
            "request",
            "apply",
            "application",
            "how can",
            "eligible"
        ])
    ):
        return "photocopy request"

    if (
        any(word in q for word in [
            "revaluation fee",
            "refundable",
            "refund"
        ])
    ):
        return "revaluation fee"

    if (
        "revaluation" in q
        or "re totaling" in q
        or "retotaling" in q
    ):
        return "revaluation"

    if (
        "grievance" in q
        or "complaint" in q
    ):
        return "examination grievance"

    if (
        "timetable" in q
        or "time table" in q
    ):
        return "examination timetable"

    if (
        "rescheduled" in q
        or "reschedule" in q
        or "alternative date" in q
    ):
        return "examination schedule"

    if (
        "ce marks" in q
        or (
            "attendance" in q
            and "finalized" in q
        )
    ):
        return "ce marks attendance"

    if (
        "supplementary" in q
        or "summer semester" in q
    ):
        return "supplementary examination"

    if (
        "re sit" in q
        or "resit" in q
    ):
        return "re sit registration"

    if (
        "eligibility" in q
        or "eligible to appear" in q
    ):
        return "eligibility"

    if (
        "admission ticket" in q
        or "hall ticket" in q
    ):
        return "admission ticket"

    if (
        "result" in q
        or "results" in q
    ):
        return "examination results"

    if (
        "30 minutes" in q
        or (
            "late" in q
            and "examination hall" in q
        )
    ):
        return "examination entry"

    return None


# =========================================================
# 9. GENERIC DOCUMENT SEARCH
# =========================================================

def get_page_text(page):

    if isinstance(page, dict):

        content = (
            page.get("content")
            or page.get("text")
            or page.get("page_content")
            or ""
        )

        page_number = (
            page.get("page_number")
            or page.get("page")
            or page.get("number")
            or "Unknown"
        )

        return clean_text(content), page_number

    return clean_text(page), "Unknown"


def keyword_search(question, document):

    question_words = set(
        normalize_text(question).split()
    )

    stop_words = {
        "what", "is", "are", "the", "a", "an",
        "of", "in", "on", "to", "for", "and",
        "who", "how", "does", "do", "can",
        "me", "explain", "define", "tell",
        "about", "mean", "means", "meant",
        "by", "with", "which", "when", "why"
    }

    question_words = {
        word
        for word in question_words
        if word not in stop_words and len(word) > 2
    }

    if not question_words:
        return []

    results = []

    for page in document:

        content, page_number = get_page_text(page)

        if not content:
            continue

        sentences = re.split(
            r"(?<=[.!?])\s+",
            content
        )

        scored_sentences = []

        for sentence in sentences:

            sentence_normalized = normalize_text(sentence)

            if not sentence_normalized:
                continue

            sentence_words = set(
                sentence_normalized.split()
            )

            matches = question_words.intersection(
                sentence_words
            )

            if not matches:
                continue

            score = len(matches) / len(question_words)

            scored_sentences.append(
                (score, sentence)
            )

        scored_sentences.sort(
            key=lambda item: item[0],
            reverse=True
        )

        if scored_sentences:

            best_score = scored_sentences[0][0]

            if best_score >= 0.35:

                selected_sentences = [
                    sentence
                    for score, sentence in scored_sentences
                    if score >= max(0.35, best_score - 0.15)
                ][:3]

                answer = " ".join(selected_sentences)

                results.append({
                    "answer": answer,
                    "page": page_number,
                    "score": best_score
                })

    results.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    return results[:3]


# =========================================================
# 10. MAIN QUESTION PROCESSOR
# =========================================================

def process_question(question):

    if not question or not str(question).strip():

        return [{
            "answer": "Please enter a valid question.",
            "page": "Not available"
        }]

    question = clean_text(question)

    document = load_document()

    # Step 1: Check special examination questions

    special_topic = identify_special_question(question)

    if special_topic in SPECIAL_ANSWERS:

        result = SPECIAL_ANSWERS[special_topic]

        return [{
            "answer": result["answer"],
            "page": result["page"]
        }]

    # Step 2: Check definitions

    definition_topic = identify_definition(question)

    if definition_topic in DEFINITIONS:

        result = DEFINITIONS[definition_topic]

        return [{
            "answer": result["answer"],
            "page": result["page"]
        }]

    # Step 3: Search the extracted PDF text

    if document:

        results = keyword_search(
            question,
            document
        )

        if results:

            return [
                {
                    "answer": item["answer"],
                    "page": item["page"]
                }
                for item in results
            ]

    # Step 4: No matching information

    return [{
        "answer": (
            "Sorry, I could not find a reliable answer "
            "to this question in the available document. "
            "Please try using different keywords."
        ),
        "page": "Not available"
    }]


# =========================================================
# 11. TEST THE QUESTION PROCESSOR DIRECTLY
# =========================================================

if __name__ == "__main__":

    test_questions = [

        "What is a Code Number?",

        "What is meant by Code of Conduct?",

        "Define Course.",

        "What is an Entire Examination?",

        "Who is an Errant Examinee?",

        "What is an Examination Centre?",

        "What is an Examination Fee?",

        "What is an Examination Room?",

        "What is ELMEC?",

        "Who is an Examinee?",

        "Who are Examiners?",

        "What are the eligibility criteria for examinations?",

        "What is an Admission Ticket?"

    ]

    for question in test_questions:

        print("\n" + "=" * 65)

        print("QUESTION:", question)

        results = process_question(question)

        for result in results:

            print("ANSWER:", result["answer"])
            print("SOURCE PAGE:", result["page"])

        print("=" * 65)

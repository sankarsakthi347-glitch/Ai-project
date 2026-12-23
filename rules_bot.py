import re
from pathlib import Path
from ai_helper import ask_ai
from faq_search import search_faq

FAQ_PATH = Path(__file__).resolve().parent / "data" / "faq.md"

TOPICS_MENU = [
    "about, location, admission, office, principal/hod",
    "departments (cse, ece, eee, mech, civil, it, aids), labs",
    "library, hostel, canteen/food, bus/transport, parking",
    "fees/scholarship, exam/hall ticket, placement/internship",
    "wifi, sports/events, rules/id card, contact/timings",
]


def has_word(text, words):
    """Return True if any keyword/phrase matches cleanly inside text."""
    for item in words:
        pattern = r"\b" + re.escape(item) + r"\b"
        if re.search(pattern, text):
            return True
    return False


def get_jarvis_response(raw_question):
    """Return a dict with 'reply', 'source', and 'topic' for UI & API."""
    question = (raw_question or "").strip().lower()

    if not question:
        return {
            "reply": "Please type a question, 'menu' for topics, or 'bye' to exit.",
            "source": "System Prompt",
            "topic": "General",
        }

    if question == "bye":
        return {
            "reply": "Powering down. Thank you for visiting JJCET! Have a safe trip and good luck!",
            "source": "Session",
            "topic": "Farewell",
        }

    if question in ("menu", "topics", "help"):
        return {
            "reply": "Available topics:\n  - " + "\n  - ".join(TOPICS_MENU),
            "source": "Topics Menu",
            "topic": "Menu",
        }

    if FAQ_PATH.exists():
        matched = search_faq(question, FAQ_PATH)
        if matched:
            return {
                "reply": matched["text"],
                "source": "Approved FAQ",
                "topic": matched["title"],
            }

    if has_word(question, ["about", "jjcet", "college", "where", "location", "address", "directions"]):
        return {
            "reply": (
                "JJ College of Engineering and Technology (JJCET) is an engineering campus. "
                "Check the main entrance board or reception for exact block directions."
            ),
            "source": "JARVIS Rules",
            "topic": "Campus & Location",
        }

    if has_word(question, ["admission", "admissions", "apply", "join", "eligibility", "counselling", "counseling", "quota"]):
        return {
            "reply": (
                "For admissions, course branches, eligibility, and counselling guidance, "
                "please visit the JJCET Admissions Office."
            ),
            "source": "JARVIS Rules",
            "topic": "Admissions",
        }

    if has_word(question, ["office", "admin", "administration", "bonafide", "certificate", "certificates", "transfer"]):
        return {
            "reply": (
                "The Administrative Office handles bonafide/other certificates, fee/record requests, "
                "and general student/visitor enquiries during working hours."
            ),
            "source": "JARVIS Rules",
            "topic": "Admin Office",
        }

    if has_word(question, ["principal", "hod", "head", "management", "dean", "meet", "appointment"]):
        return {
            "reply": (
                "To meet the Principal, HOD, or management, please check at the main reception "
                "or administrative office for visiting hours and prior appointment rules."
            ),
            "source": "JARVIS Rules",
            "topic": "Leadership & Appointments",
        }

    if has_word(question, ["department", "departments", "branch", "branches", "course", "courses", "cse", "ece", "eee", "mech", "mechanical", "civil", "it", "aids", "ai"]):
        return {
            "reply": (
                "Academic departments (such as CSE, ECE, EEE, Mechanical, Civil, IT, AI & DS, etc.) "
                "handle subject timetables, class schedules, and department notices."
            ),
            "source": "JARVIS Rules",
            "topic": "Departments",
        }

    if has_word(question, ["lab", "labs", "laboratory", "workshop", "computer", "system"]):
        return {
            "reply": (
                "Laboratories and computer centres are used for practical sessions under faculty "
                "and lab instructor guidance; follow lab safety and system usage rules."
            ),
            "source": "JARVIS Rules",
            "topic": "Labs & Workshops",
        }

    if has_word(question, ["library", "book", "books", "reading", "journal", "journals"]):
        return {
            "reply": (
                "The library is open on working days. Bring your ID card or get visitor permission "
                "at the desk, and follow silent reading and book-return rules."
            ),
            "source": "JARVIS Rules",
            "topic": "Library",
        }

    if has_word(question, ["hostel", "room", "rooms", "stay", "accommodation", "mess", "warden"]):
        return {
            "reply": (
                "Hostel rooms, mess timings, and stay permissions are managed by the Hostel Warden "
                "and Student Affairs / Hostel Office."
            ),
            "source": "JARVIS Rules",
            "topic": "Hostel & Mess",
        }

    if has_word(question, ["canteen", "food", "lunch", "breakfast", "snacks", "tea", "coffee", "water"]):
        return {
            "reply": (
                "Food, snacks, and drinking water are available on campus during working/break hours. "
                "Check the canteen/campus map for exact locations."
            ),
            "source": "JARVIS Rules",
            "topic": "Canteen",
        }

    if has_word(question, ["bus", "buses", "transport", "transportation", "route", "routes", "pass", "parking", "gate", "security"]):
        return {
            "reply": (
                "Bus routes, bus pass details, and visitor/vehicle parking rules are handled by the "
                "Transport Office and main gate security."
            ),
            "source": "JARVIS Rules",
            "topic": "Transport & Parking",
        }

    if has_word(question, ["fee", "fees", "scholarship", "payment", "pay", "receipt", "due"]):
        return {
            "reply": (
                "Tuition/other fees, receipts, and scholarship details are handled at the "
                "Accounts / Fee Section."
            ),
            "source": "JARVIS Rules",
            "topic": "Fees & Scholarship",
        }

    if has_word(question, ["exam", "exams", "examination", "hall ticket", "timetable", "syllabus", "arrear", "result", "results", "marks"]):
        return {
            "reply": (
                "Exam dates, hall tickets, internal marks, and results are coordinated by the "
                "Controller of Examinations (COE) / Exam Cell and your department."
            ),
            "source": "JARVIS Rules",
            "topic": "Examinations",
        }

    if has_word(question, ["placement", "placements", "internship", "internships", "training", "job", "interview", "t&p"]):
        return {
            "reply": (
                "Campus placements, internships, and soft-skills/technical training are managed by "
                "the Training & Placement (T&P) Cell."
            ),
            "source": "JARVIS Rules",
            "topic": "Placements",
        }

    if has_word(question, ["wifi", "wi-fi", "internet", "network"]):
        return {
            "reply": (
                "Campus Wi-Fi and network access follow college IT/admin guidelines. "
                "Contact the college IT/admin desk if you need login or network help."
            ),
            "source": "JARVIS Rules",
            "topic": "Wi-Fi & IT",
        }

    if has_word(question, ["sport", "sports", "game", "games", "ground", "event", "events", "symposium", "fest", "club"]):
        return {
            "reply": (
                "Sports facilities, grounds, and department/college events or symposiums are "
                "announced through faculty coordinators and student notices."
            ),
            "source": "JARVIS Rules",
            "topic": "Sports & Events",
        }

    if has_word(question, ["rule", "rules", "id", "id card", "dress", "code", "ragging", "discipline"]):
        return {
            "reply": (
                "Visitors and students must carry valid ID/visitor passes, follow dress code and "
                "campus discipline rules, and maintain a safe, ragging-free environment."
            ),
            "source": "JARVIS Rules",
            "topic": "Rules & Discipline",
        }

    if has_word(question, ["contact", "phone", "mobile", "email", "website", "timing", "timings", "hours", "open", "close"]):
        return {
            "reply": (
                "For official phone numbers, email ID, website links, and exact daily timings, "
                "please check JJCET's official website or contact the reception/admin office."
            ),
            "source": "JARVIS Rules",
            "topic": "Contact & Timings",
        }

    ai_reply = ask_ai(raw_question)
    if ai_reply:
        return {
            "reply": ai_reply,
            "source": "Gemini AI",
            "topic": "AI Assistant",
        }

    return {
        "reply": (
            "I do not have exact info on that question yet. "
            "Please ask at the JJCET reception or administrative office."
        ),
        "source": "Reception Fallback",
        "topic": "Unmatched",
    }


def get_jarvis_reply(raw_question):
    """Return plain text JARVIS reply string."""
    return get_jarvis_response(raw_question)["reply"]


if __name__ == "__main__":
    print("=" * 56)
    print("JARVIS Online! JJCET Campus Visitor & Student Helper.")
    print("Type 'menu' to see topics, 'reset' to reset counts, or 'bye' to exit.")
    print("=" * 56)

    asked_count = 0
    unknown_count = 0

    while True:
        raw = input("\nJARVIS > ").strip()
        question = raw.lower()

        if not question:
            print("JARVIS: Please type a question, 'menu' for topics, or 'bye' to exit.")
            continue

        if question == "bye":
            print(
                f"\nJARVIS: Powering down. Thank you for visiting JJCET! "
                f"Questions handled: {asked_count} | Unanswered: {unknown_count}"
            )
            print("JARVIS: Have a safe trip and good luck!")
            break

        if question == "reset":
            asked_count = 0
            unknown_count = 0
            print("JARVIS: Counters reset to 0.")
            continue

        asked_count += 1
        result = get_jarvis_response(raw)
        print(f"JARVIS [{result['source']} - {result['topic']}]: {result['reply']}")
        if result["source"] == "Reception Fallback":
            unknown_count += 1

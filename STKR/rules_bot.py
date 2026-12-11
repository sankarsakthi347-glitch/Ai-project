import re

print("=" * 56)
print("JARVIS Online! JJCET Campus Visitor & Student Helper.")
print("Type 'menu' to see topics, 'reset' to reset counts, or 'bye' to exit.")
print("=" * 56)


def has_word(text, words):
    """Return True if any keyword/phrase matches cleanly inside text."""
    for item in words:
        pattern = r"\b" + re.escape(item) + r"\b"
        if re.search(pattern, text):
            return True
    return False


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

    if question in ("menu", "topics", "help"):
        print("JARVIS: Available topics:")
        print("  - about, location, admission, office, principal/hod")
        print("  - departments (cse, ece, eee, mech, civil, it, aids), labs")
        print("  - library, hostel, canteen/food, bus/transport, parking")
        print("  - fees/scholarship, exam/hall ticket, placement/internship")
        print("  - wifi, sports/events, rules/id card, contact/timings")

    elif has_word(question, ["about", "jjcet", "college", "where", "location", "address", "directions"]):
        print(
            "JARVIS: JJ College of Engineering and Technology (JJCET) is an engineering campus. "
            "Check the main entrance board or reception for exact block directions."
        )

    elif has_word(question, ["admission", "admissions", "apply", "join", "eligibility", "counselling", "counseling", "quota"]):
        print(
            "JARVIS: For admissions, course branches, eligibility, and counselling guidance, "
            "please visit the JJCET Admissions Office."
        )

    elif has_word(question, ["office", "admin", "administration", "bonafide", "certificate", "certificates", "transfer"]):
        print(
            "JARVIS: The Administrative Office handles bonafide/other certificates, fee/record requests, "
            "and general student/visitor enquiries during working hours."
        )

    elif has_word(question, ["principal", "hod", "head", "management", "dean", "meet", "appointment"]):
        print(
            "JARVIS: To meet the Principal, HOD, or management, please check at the main reception "
            "or administrative office for visiting hours and prior appointment rules."
        )

    elif has_word(question, ["department", "departments", "branch", "branches", "course", "courses", "cse", "ece", "eee", "mech", "mechanical", "civil", "it", "aids", "ai"]):
        print(
            "JARVIS: Academic departments (such as CSE, ECE, EEE, Mechanical, Civil, IT, AI & DS, etc.) "
            "handle subject timetables, class schedules, and department notices."
        )

    elif has_word(question, ["lab", "labs", "laboratory", "workshop", "computer", "system"]):
        print(
            "JARVIS: Laboratories and computer centres are used for practical sessions under faculty "
            "and lab instructor guidance; follow lab safety and system usage rules."
        )

    elif has_word(question, ["library", "book", "books", "reading", "journal", "journals"]):
        print(
            "JARVIS: The library is open on working days. Bring your ID card or get visitor permission "
            "at the desk, and follow silent reading and book-return rules."
        )

    elif has_word(question, ["hostel", "room", "rooms", "stay", "accommodation", "mess", "warden"]):
        print(
            "JARVIS: Hostel rooms, mess timings, and stay permissions are managed by the Hostel Warden "
            "and Student Affairs / Hostel Office."
        )

    elif has_word(question, ["canteen", "food", "lunch", "breakfast", "snacks", "tea", "coffee", "water"]):
        print(
            "JARVIS: Food, snacks, and drinking water are available on campus during working/break hours. "
            "Check the canteen/campus map for exact locations."
        )

    elif has_word(question, ["bus", "buses", "transport", "transportation", "route", "routes", "pass", "parking", "gate", "security"]):
        print(
            "JARVIS: Bus routes, bus pass details, and visitor/vehicle parking rules are handled by the "
            "Transport Office and main gate security."
        )

    elif has_word(question, ["fee", "fees", "scholarship", "payment", "pay", "receipt", "due"]):
        print(
            "JARVIS: Tuition/other fees, receipts, and scholarship details are handled at the "
            "Accounts / Fee Section."
        )

    elif has_word(question, ["exam", "exams", "examination", "hall ticket", "timetable", "syllabus", "arrear", "result", "results", "marks"]):
        print(
            "JARVIS: Exam dates, hall tickets, internal marks, and results are coordinated by the "
            "Controller of Examinations (COE) / Exam Cell and your department."
        )

    elif has_word(question, ["placement", "placements", "internship", "internships", "training", "job", "interview", "t&p"]):
        print(
            "JARVIS: Campus placements, internships, and soft-skills/technical training are managed by "
            "the Training & Placement (T&P) Cell."
        )

    elif has_word(question, ["wifi", "wi-fi", "internet", "network"]):
        print(
            "JARVIS: Campus Wi-Fi and network access follow college IT/admin guidelines. "
            "Contact the college IT/admin desk if you need login or network help."
        )

    elif has_word(question, ["sport", "sports", "game", "games", "ground", "event", "events", "symposium", "fest", "club"]):
        print(
            "JARVIS: Sports facilities, grounds, and department/college events or symposiums are "
            "announced through faculty coordinators and student notices."
        )

    elif has_word(question, ["rule", "rules", "id", "id card", "dress", "code", "ragging", "discipline"]):
        print(
            "JARVIS: Visitors and students must carry valid ID/visitor passes, follow dress code and "
            "campus discipline rules, and maintain a safe, ragging-free environment."
        )

    elif has_word(question, ["contact", "phone", "mobile", "email", "website", "timing", "timings", "hours", "open", "close"]):
        print(
            "JARVIS: For official phone numbers, email ID, website links, and exact daily timings, "
            "please check JJCET's official website or contact the reception/admin office."
        )

    else:
        unknown_count += 1
        print(
            "JARVIS: I do not have exact info on that question yet. "
            "Please ask at the JJCET reception or administrative office."
        )
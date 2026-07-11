
import os
import sqlite3
import bcrypt

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "schemes.db")

def hash_password(plain_password: str) -> str:
    return bcrypt.hashpw(plain_password.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")

def create_tables(conn: sqlite3.Connection) -> None:
    cur = conn.cursor()

    cur.executescript(
        """
        DROP TABLE IF EXISTS admins;
        DROP TABLE IF EXISTS schemes;
        DROP TABLE IF EXISTS faq;
        DROP TABLE IF EXISTS applications;

        CREATE TABLE admins (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            name TEXT NOT NULL
        );

        CREATE TABLE schemes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            category TEXT NOT NULL,
            department TEXT NOT NULL,
            description TEXT,
            min_age INTEGER DEFAULT 0,
            max_age INTEGER DEFAULT 120,
            gender TEXT DEFAULT 'All',
            occupation TEXT DEFAULT 'All',
            annual_income_limit INTEGER DEFAULT 999999999,
            community TEXT DEFAULT 'All',
            disability TEXT DEFAULT 'All',
            marital_status TEXT DEFAULT 'All',
            district TEXT DEFAULT 'All Tamil Nadu',
            status TEXT DEFAULT 'Applications Open',
            benefits TEXT,
            documents TEXT,
            deadline TEXT,
            official_link TEXT
        );

        CREATE TABLE faq (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            question TEXT NOT NULL,
            answer TEXT NOT NULL
        );

        CREATE TABLE applications (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            scheme_id INTEGER,
            applicant_name TEXT,
            age INTEGER,
            gender TEXT,
            occupation TEXT,
            income INTEGER,
            community TEXT,
            status TEXT DEFAULT 'Submitted',
            FOREIGN KEY (scheme_id) REFERENCES schemes (id)
        );
        """
    )
    conn.commit()

def seed_admin(conn: sqlite3.Connection) -> None:
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO admins (username, password, name) VALUES (?, ?, ?)",
        ("admin", hash_password("Admin@123"), "Portal Administrator"),
    )
    conn.commit()

def seed_schemes(conn: sqlite3.Connection) -> None:
    cur = conn.cursor()
    schemes = [
        (
            "Moovalur Ramamirtham Ammaiyar Ninaivu Marriage Assistance Scheme",
            "Women", "Social Welfare",
            "Financial assistance for the marriage of poor women to help ease the economic burden on families.",
            18, 50, "Female", "All", 72000, "All", "All", "Unmarried",
            "All Tamil Nadu", "Applications Open",
            "One-time cash assistance of Rs. 25,000 along with 8 grams of gold for the thali.",
            "Ration Card, Community Certificate, Income Certificate, Age Proof, Marriage Invitation",
            "2026-12-31", "https://www.tn.gov.in/scheme/data_view/6893",
        ),
        (
            "Pudhumai Penn Scheme",
            "Student", "Education",
            "Monthly financial assistance for girl students from Government and Government-aided schools who pursue higher education.",
            17, 25, "Female", "Student", 250000, "All", "All", "All",
            "All Tamil Nadu", "Applications Open",
            "Rs. 1,000 per month deposited directly into the student's bank account until graduation.",
            "Aadhaar Card, Bank Passbook, 12th Mark Sheet, Income Certificate, College Admission Proof",
            "2026-09-30", "https://pudhumaipenn.tnschools.gov.in",
        ),
        (
            "Chief Minister's Uzhavar Padhukappu Thittam (Farmer Security Scheme)",
            "Farmer", "Agriculture",
            "Insurance and financial security scheme protecting farmers against crop loss, accidents and natural calamities.",
            18, 70, "All", "Farmer", 200000, "All", "All", "All",
            "All Tamil Nadu", "Applications Open",
            "Insurance cover up to Rs. 2,00,000 and compensation for crop damage due to natural disasters.",
            "Patta/Chitta, Aadhaar Card, Bank Passbook, Land Ownership Proof",
            "2026-11-15", "https://www.tnagrisnet.tn.gov.in",
        ),
        (
            "Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)",
            "Health", "Health",
            "Cashless treatment scheme covering major illnesses for families with an annual income below the prescribed limit.",
            0, 120, "All", "All", 400000, "All", "All", "All",
            "All Tamil Nadu", "Applications Open",
            "Cashless treatment up to Rs. 5,00,000 per family per year at empanelled hospitals.",
            "Ration Card, Aadhaar Card, Income Certificate",
            "2026-12-31", "https://www.cmchistn.com",
        ),
        (
            "Free Laptop Scheme for Students",
            "Student", "Education",
            "Free laptops distributed to meritorious students of Government and Government-aided schools and colleges.",
            15, 22, "All", "Student", 200000, "All", "All", "All",
            "All Tamil Nadu", "Applications Open",
            "One free laptop per eligible student to support digital learning.",
            "Aadhaar Card, Mark Sheet, Bonafide Certificate from Institution",
            "2026-08-20", "https://www.elcot.in",
        ),
        (
            "Tamil Nadu Old Age Pension Scheme",
            "Senior Citizen", "Social Welfare",
            "Monthly pension for destitute senior citizens who have no means of livelihood or family support.",
            60, 120, "All", "Unemployed", 24000, "All", "All", "All",
            "All Tamil Nadu", "Applications Open",
            "Monthly pension of Rs. 1,000 disbursed through the local Taluk office.",
            "Aadhaar Card, Age Proof, Income Certificate, Bank Passbook",
            "2026-12-31", "https://www.tnsocialwelfare.tn.gov.in",
        ),
        (
            "Differently Abled Marriage Assistance Scheme",
            "Differently Abled", "Social Welfare",
            "Assistance to encourage marriage of differently-abled persons and support their integration into society.",
            18, 50, "All", "All", 72000, "All", "Yes", "Unmarried",
            "All Tamil Nadu", "Applications Open",
            "Cash assistance of Rs. 25,000 to the differently-abled bride/groom.",
            "Disability Certificate, Aadhaar Card, Marriage Certificate, Income Certificate",
            "2026-10-31", "https://www.tn.gov.in/differentlyabled",
        ),
        (
            "Chief Minister's Green House Scheme",
            "Housing", "Housing",
            "Financial support for construction of eco-friendly houses for economically weaker families.",
            21, 65, "All", "All", 120000, "All", "All", "All",
            "All Tamil Nadu", "Closing Soon",
            "Subsidy up to Rs. 2,00,000 for construction of a new eco-friendly house.",
            "Patta, Aadhaar Card, Income Certificate, Site Photograph",
            "2026-07-31", "https://www.tnrd.gov.in",
        ),
        (
            "Unemployment Stipend Scheme",
            "Employment", "Labour",
            "Monthly stipend for registered unemployed youth actively seeking employment through the Employment Exchange.",
            18, 35, "All", "Unemployed", 150000, "All", "All", "All",
            "All Tamil Nadu", "Applications Open",
            "Monthly stipend of Rs. 1,500 for up to two years while seeking employment.",
            "Aadhaar Card, Educational Certificates, Employment Exchange Registration",
            "2026-12-31", "https://www.tnvelaivaaippu.gov.in",
        ),
        (
            "Free Bus Travel Scheme for Women",
            "Women", "Social Welfare",
            "Free travel in ordinary/express Government buses across Tamil Nadu for women and transgender persons.",
            0, 120, "Female", "All", 999999999, "All", "All", "All",
            "All Tamil Nadu", "Applications Open",
            "100% free bus fare on Government-operated ordinary and express buses within Tamil Nadu.",
            "Aadhaar Card (for the free travel smart card)",
            "2026-12-31", "https://www.tnstc.in",
        ),
        (
            "Marine Fishermen Relief Fund",
            "Others", "Agriculture",
            "Relief assistance for marine fishermen families during the fishing ban period.",
            18, 70, "All", "Farmer", 100000, "All", "All", "All",
            "Coastal Districts", "Applications Open",
            "Cash relief of Rs. 5,000 per family during the annual fishing ban period.",
            "Fisherman ID Card, Aadhaar Card, Bank Passbook",
            "2026-06-30", "https://www.fisheries.tn.gov.in",
        ),
        (
            "Free Sewing Machine Scheme",
            "Women", "Social Welfare",
            "Distribution of free sewing machines to poor women to help them earn a livelihood.",
            18, 60, "Female", "Self Employed", 72000, "All", "All", "All",
            "All Tamil Nadu", "Closed",
            "One free electric sewing machine along with a basic tailoring training certificate.",
            "Ration Card, Aadhaar Card, Income Certificate",
            "2026-03-31", "https://www.tnsocialwelfare.tn.gov.in",
        ),
    ]

    cur.executemany(
        """
        INSERT INTO schemes (
            name, category, department, description, min_age, max_age, gender,
            occupation, annual_income_limit, community, disability, marital_status,
            district, status, benefits, documents, deadline, official_link
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        schemes,
    )
    conn.commit()

def seed_faq(conn: sqlite3.Connection) -> None:
    cur = conn.cursor()
    faqs = [
        ("How do I apply for a scheme?",
         "Search for the scheme on the Search page or Home page, open its details, and click the official website link to apply through the concerned department portal."),
        ("What documents are commonly required?",
         "Most schemes require Aadhaar Card, Ration Card, Income Certificate and Community Certificate. Each scheme's details page lists its exact document requirements."),
        ("How can I check if I am eligible for a scheme?",
         "Use the Eligibility Checker page. Enter your age, gender, occupation, community, income, disability status, marital status and district to instantly see which schemes you qualify for."),
        ("Is this portal available in Tamil?",
         "Yes. Use the language selector on the landing page or sidebar to switch the entire interface between English and Tamil."),
        ("Who do I contact for help?",
         "Visit the Contact page for the official Tamil Nadu Government helpline number, email address and website."),
    ]
    cur.executemany("INSERT INTO faq (question, answer) VALUES (?, ?)", faqs)
    conn.commit()

def main() -> None:
    if os.path.exists(DB_PATH):
        os.remove(DB_PATH)

    conn = sqlite3.connect(DB_PATH)
    try:
        create_tables(conn)
        seed_admin(conn)
        seed_schemes(conn)
        seed_faq(conn)
        print(f"Database created successfully at: {DB_PATH}")
        print("Default admin login -> username: admin | password: Admin@123")
    finally:
        conn.close()

if __name__ == "__main__":
    main()

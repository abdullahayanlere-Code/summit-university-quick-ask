import sqlite3
import os

# Get the directory where this script is located
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, 'database', 'summit_helpdesk.db')

def init_database():
    """Initialize the database and create tables"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Create FAQs table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS faqs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            question TEXT NOT NULL,
            answer TEXT NOT NULL,
            category TEXT NOT NULL,
            keywords TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Create chat history table (optional, for future use)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS chat_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_question TEXT NOT NULL,
            bot_response TEXT NOT NULL,
            source TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    conn.commit()
    conn.close()
    print("✅ Database initialized successfully!")

def populate_faqs():
    """Populate the database with FAQ data"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Clear existing FAQs (for fresh start)
    cursor.execute('DELETE FROM faqs')
    
    # FAQ Data - Organized by category
    faqs = [
        # CATEGORY 1: GENERAL INFORMATION
        {
            "question": "What is Summit University Offa?",
            "answer": "Summit University Offa (SUNO) is a private university located in Offa, Kwara State, Nigeria. It was founded in 2015 by the Ansar-Ud-Deen Society of Nigeria (ADSN), an Islamic educational organization. The university officially began operations in November 2016 and is NUC accredited.",
            "category": "General Information",
            "keywords": "summit university, suno, about, what is, offa, private university, nuc accredited, adsn"
        },
        {
            "question": "Where is Summit University located?",
            "answer": "Summit University is located at Dr. Tunji Olagunju Street (Irra Road), Offa, Kwara State, Nigeria.",
            "category": "General Information",
            "keywords": "location, address, where, offa, kwara state, irra road"
        },
        {
            "question": "Is Summit University a religious school?",
            "answer": "While Summit University was founded by an Islamic organization (Ansar-Ud-Deen Society), it accepts students of all religious backgrounds. The university promotes good morals alongside quality education.",
            "category": "General Information",
            "keywords": "religious, islamic, christian, all religions, faith-based"
        },
        {
            "question": "Is Summit University accredited?",
            "answer": "Yes, Summit University is fully accredited by the National Universities Commission (NUC) of Nigeria.",
            "category": "General Information",
            "keywords": "accredited, nuc, accreditation, approved, recognized"
        },
        {
            "question": "What are the contact details for Summit University?",
            "answer": "You can contact the university through: Phone: +234 903 802 2757, +234 806 264 6786, Website: summituniversity.edu.ng, Location: Dr. Tunji Olagunju Street, Offa, Kwara State",
            "category": "General Information",
            "keywords": "contact, phone number, email, website, reach, call"
        },
        
        # CATEGORY 2: ACADEMIC PROGRAMS
        {
            "question": "What colleges does Summit University have?",
            "answer": "Summit University has 5 colleges: 1) College of Management and Social Sciences (CMSS), 2) College of Natural and Applied Sciences (CONAS), 3) College of Arts and Islamic Studies (CAIS), 4) Kola Balogun College of Artificial Intelligence and Digital Engineering (KBCOAIDE), 5) College of Innovation and Computing Technology (COICT)",
            "category": "Academic Programs",
            "keywords": "colleges, faculties, departments, schools, cmss, conas, cais, kbcoaide, coict"
        },
        {
            "question": "What courses are in COICT?",
            "answer": "COICT (College of Innovation and Computing Technology) offers: Computer Science, Cybersecurity, Data Science, Information Technology, and Software Engineering.",
            "category": "Academic Programs",
            "keywords": "coict, computer science, cybersecurity, data science, it, software engineering, tech courses"
        },
        {
            "question": "What courses are in KBCOAIDE?",
            "answer": "KBCOAIDE (Kola Balogun College of AI and Digital Engineering) offers: Mechatronics Engineering, Communication Engineering, Computer Engineering, and Electrical and Electronics Engineering.",
            "category": "Academic Programs",
            "keywords": "kbcoaide, engineering, mechatronics, communication engineering, computer engineering, electrical"
        },
        {
            "question": "What courses are in CMSS?",
            "answer": "CMSS (College of Management and Social Sciences) offers: Accounting, Business Administration, Economics, Mass Communication, and Political Science.",
            "category": "Academic Programs",
            "keywords": "cmss, accounting, business, economics, mass comm, political science, management"
        },
        {
            "question": "What courses are in CONAS?",
            "answer": "CONAS (College of Natural and Applied Sciences) offers: Biology, Biochemistry, Botany, Chemistry, Mathematics, Microbiology, and Physics.",
            "category": "Academic Programs",
            "keywords": "conas, science, biology, chemistry, physics, mathematics, biochemistry, microbiology"
        },
        {
            "question": "Does Summit University offer postgraduate programs?",
            "answer": "Yes, Summit University offers postgraduate programs (PGD, M.Sc, Ph.D) in: Accounting, Business Administration, Computer Science, and Mass Communication.",
            "category": "Academic Programs",
            "keywords": "postgraduate, masters, phd, pgd, msc, graduate school"
        },
        
        # CATEGORY 3: SCHOOL FEES
        {
            "question": "How much is the school fee for new students?",
            "answer": "For the 2024/2025 academic session, new students (100 Level) pay between ₦693,000 to ₦753,000 depending on the course. This includes an acceptance fee of ₦50,000 (one-time, non-refundable).",
            "category": "School Fees",
            "keywords": "school fees, tuition, cost, how much, 100 level, new students, freshers"
        },
        {
            "question": "How much is the school fee for returning students?",
            "answer": "Returning students pay: 200 & 300 Level: ₦643,000 to ₦703,000, 400 Level: ₦643,000 to ₦703,000. Fees vary by course and college.",
            "category": "School Fees",
            "keywords": "returning students, 200 level, 300 level, 400 level, fees"
        },
        {
            "question": "Can I pay school fees in installments?",
            "answer": "Yes, school fees can be paid in 3 installments: 1st installment upon resumption for first semester, 2nd installment before resumption for second semester, 3rd installment before commencement of second semester examination.",
            "category": "School Fees",
            "keywords": "installment, payment plan, pay in parts, split payment"
        },
        {
            "question": "How much is the acceptance fee?",
            "answer": "The acceptance fee is ₦50,000 for all newly admitted students. This is a one-time, non-refundable payment.",
            "category": "School Fees",
            "keywords": "acceptance fee, admission fee, 50000"
        },
        
        # CATEGORY 4: SCHOLARSHIPS
        {
            "question": "Does Summit University offer scholarships?",
            "answer": "Yes! Summit University offers both full and partial scholarships for outstanding students, particularly in STEM fields (Science, Technology, Engineering, Mathematics).",
            "category": "Scholarships",
            "keywords": "scholarship, financial aid, free tuition, bursary, stem scholarship"
        },
        {
            "question": "Which courses are eligible for scholarships?",
            "answer": "Scholarships are commonly available for: All courses in College of Innovation and Computing Technology (COICT), All courses in Kola Balogun College of AI and Digital Engineering (KBCOAIDE), and B.Sc. Accounting. Other courses may also have scholarship opportunities depending on donor availability.",
            "category": "Scholarships",
            "keywords": "scholarship courses, eligible, coict scholarship, engineering scholarship, accounting scholarship"
        },
        {
            "question": "How do I apply for scholarships?",
            "answer": "To apply for scholarships: Visit summituniversity.edu.ng/scholarship, complete the online scholarship application form when available. Scholarships are announced during admission processes or during the academic session.",
            "category": "Scholarships",
            "keywords": "apply scholarship, scholarship application, how to apply"
        },
        {
            "question": "How is the scholarship selection done?",
            "answer": "The scholarship selection process may involve an online or physical examination (depending on the university's decision), academic merit assessment, and need-based evaluation. Prepare well for the scholarship exam when announced.",
            "category": "Scholarships",
            "keywords": "scholarship exam, selection process, scholarship test"
        },
        
        # CATEGORY 5: ADMISSION
        {
            "question": "What are the JAMB admission requirements?",
            "answer": "UTME candidates must have: 5 O'Level credits including English Language and Mathematics (in not more than 2 sittings), acceptable JAMB UTME score, Summit University must be chosen as 1st choice in JAMB, and pass the Post-UTME screening examination.",
            "category": "Admission",
            "keywords": "jamb, utme, admission requirements, olevel, post utme"
        },
        {
            "question": "What are Direct Entry requirements?",
            "answer": "Direct Entry candidates must have: 5 O'Level credits including English and Mathematics, Lower Credit in National Diploma (ND) in relevant field, OR minimum of 2 points in relevant A'Level subjects.",
            "category": "Admission",
            "keywords": "direct entry, de, nd, alevel, admission"
        },
        {
            "question": "How do I apply for admission?",
            "answer": "To apply: Visit summituniversity.edu.ng, create an account on the admission portal, fill the online application form, upload required documents (O'Level results, JAMB result, passport), pay the application fee, and submit your application.",
            "category": "Admission",
            "keywords": "apply, application, admission process, how to apply"
        },
        {
            "question": "When does admission usually open?",
            "answer": "Admission typically opens after JAMB registration closes, usually around June/July. Check the university website regularly for updates on admission.",
            "category": "Admission",
            "keywords": "admission date, when, opening, june, july"
        },
        
        # CATEGORY 6: HOSTEL & ACCOMMODATION
        {
            "question": "Is hostel accommodation compulsory?",
            "answer": "Hostel accommodation is generally compulsory for students, especially freshers. However, exemptions may be granted for students with valid health reasons (with medical documentation), personal circumstances that are approved by the university, or students who have family/guardian residence in Offa (subject to approval).",
            "category": "Hostel",
            "keywords": "hostel, accommodation, compulsory, mandatory, exemption"
        },
        {
            "question": "How many people share a room in the hostel?",
            "answer": "Hostel rooms accommodate a maximum of 4 students per room. Room allocation is done by the university during registration.",
            "category": "Hostel",
            "keywords": "roommates, room sharing, how many per room, 4 in a room"
        },
        {
            "question": "Are there water and electricity in the hostel?",
            "answer": "Yes! The hostels have regular water supply for students and electricity supply with backup solar panels to ensure continuous power.",
            "category": "Hostel",
            "keywords": "water, electricity, light, power, solar, facilities"
        },
        {
            "question": "Can I cook in the hostel?",
            "answer": "Yes, cooking is allowed in the hostel kitchen. However, you MUST use a stove for cooking. Gas cylinders and other heating materials are strictly prohibited for safety reasons.",
            "category": "Hostel",
            "keywords": "cooking, kitchen, stove, gas cylinder, cook food"
        },
        {
            "question": "Who do I contact for hostel problems?",
            "answer": "If you have hostel-related issues, contact your Level Adviser for guidance and support, speak to the hostel management, or report to Student Affairs Office.",
            "category": "Hostel",
            "keywords": "hostel issues, problems, level adviser, complaints"
        },
        {
            "question": "What time is hostel curfew?",
            "answer": "Hostel curfew times are: Girls' hostel: 8:00 PM, Boys' hostel: 9:00 PM. All students must be in their hostels by these times.",
            "category": "Hostel",
            "keywords": "curfew, closing time, hostel time, lockdown"
        },
        
        # CATEGORY 7: CAMPUS LIFE
        {
            "question": "Where can students eat on campus?",
            "answer": "Students can eat at the university cafeteria on campus. The cafeteria offers various meals with prices ranging from ₦500 to ₦5,000 or more depending on your budget and meal choice. The most popular quick option is beans and bread!",
            "category": "Campus Life",
            "keywords": "cafeteria, food, eat, meal, beans, bread, lunch, dinner"
        },
        {
            "question": "Can I order food delivery to campus?",
            "answer": "Yes, students can order food delivery from outside services to campus.",
            "category": "Campus Life",
            "keywords": "food delivery, glovo, jumia food, order food"
        },
        {
            "question": "Are there banks or ATMs on campus?",
            "answer": "There are no banks or ATMs directly on campus. However, there are Point of Sale (POS) terminals in the cafeteria where students can withdraw or deposit money.",
            "category": "Campus Life",
            "keywords": "bank, atm, pos, withdraw money, cash"
        },
        {
            "question": "Where can I buy snacks and provisions?",
            "answer": "There are butteries (small shops) in both boys' and girls' hostels where you can buy snacks and provisions.",
            "category": "Campus Life",
            "keywords": "buttery, provisions, snacks, shop, buy"
        },
        {
            "question": "Which network works best on campus?",
            "answer": "Network connectivity can be biased depending on your provider, but on an average day: Glo has the best connectivity, MTN comes second, Airtel and others follow. However, network performance can vary.",
            "category": "Campus Life",
            "keywords": "network, mtn, glo, airtel, 9mobile, internet, data"
        },
        {
            "question": "Are there places to relax on campus?",
            "answer": "Yes! Popular relaxation spots include: The Love Garden - a dedicated section for sitting and hanging out with friends, various open spaces around campus, cafeteria area with table tennis, and student lounges.",
            "category": "Campus Life",
            "keywords": "relax, hangout, love garden, chill, recreation"
        },
        {
            "question": "What recreational facilities are available?",
            "answer": "The campus has: table tennis in the cafeteria area, football fields for recreation, e-gaming (Call of Duty Mobile runs smoothly!), and various sports facilities.",
            "category": "Campus Life",
            "keywords": "recreation, sports, table tennis, football, gaming, codm, play"
        },
        {
            "question": "Can I charge my phone on campus?",
            "answer": "Yes, there are charging points in school areas where you can charge your gadgets during the day.",
            "category": "Campus Life",
            "keywords": "charge phone, charging, laptop, power bank"
        },
        {
            "question": "Are there computer labs?",
            "answer": "Yes! Summit University has computer labs for courses where you can complete assignments, a physical library with academic resources, and an e-library for digital access to materials.",
            "category": "Campus Life",
            "keywords": "computer lab, library, e-library, assignment, study"
        },
        {
            "question": "Where can I hang out in Offa town?",
            "answer": "While Offa is a smaller town compared to major cities, there are fun spots including: cinema, pool houses, hotels, and basic hangout spots. Establishments are modest but decent for recreation.",
            "category": "Campus Life",
            "keywords": "offa town, hangout, cinema, pool house, outside campus"
        },
        {
            "question": "How do students move around Offa?",
            "answer": "Common transport options include: tricycles (Keke NAPEP) - most common, motorcycles (Okada), personal vehicles, and walking for nearby locations.",
            "category": "Campus Life",
            "keywords": "transport, keke, okada, tricycle, bike, movement"
        },
        
        # CATEGORY 8: RELIGIOUS & SOCIAL
        {
            "question": "Are there religious facilities on campus?",
            "answer": "Yes! Summit University has a mosque on campus for Muslim students to perform their religious activities. Students are also allowed to attend church services off-campus. The university respects all religious beliefs.",
            "category": "Religious & Social",
            "keywords": "mosque, church, prayer, religion, worship, muslim, christian"
        },
        {
            "question": "Are there student organizations?",
            "answer": "Yes, there are various student organizations including: Muslim Students Society of Nigeria (MSSN), departmental associations, sports clubs, and other interest-based groups.",
            "category": "Religious & Social",
            "keywords": "mssn, student union, clubs, organizations, groups"
        },
        {
            "question": "Are relationships allowed on campus?",
            "answer": "Relationships are a personal matter. However, given the religious beliefs and background of the school, only married couples are officially recognized. Students should conduct themselves with dignity.",
            "category": "Religious & Social",
            "keywords": "relationship, dating, boyfriend, girlfriend, married"
        },
        
        # CATEGORY 9: ACADEMIC CALENDAR & REGISTRATION
        {
            "question": "When does first semester start?",
            "answer": "The first semester typically begins in September. However, the exact date depends on the academic calendar released by the university each session.",
            "category": "Academic Calendar",
            "keywords": "first semester, resumption, september, when school starts"
        },
        {
            "question": "What time do lectures start?",
            "answer": "Lectures typically start at 8:00 AM. Make sure to always be punctual!",
            "category": "Academic Calendar",
            "keywords": "lecture time, class time, 8am, morning"
        },
        {
            "question": "How do I register for courses?",
            "answer": "To register: Log into the student portal with your credentials, navigate to course registration section, select courses for your level (consult your department), submit registration, and print your form. Course registration must be done within the specified period!",
            "category": "Academic Calendar",
            "keywords": "course registration, register courses, student portal"
        },
        {
            "question": "Where do I get my student ID card?",
            "answer": "Student ID cards are obtained from the Registry Department. You'll be informed during orientation week about the process and requirements.",
            "category": "Academic Calendar",
            "keywords": "id card, student card, registry, identification"
        },
        {
            "question": "What should I do in my first week as a fresher?",
            "answer": "During your first week: Attend Freshers' Orientation (mandatory), complete registration, get student ID from Registry, apply for hostel, register for courses on portal, join departmental association, familiarize with campus, and get faculty handbook.",
            "category": "Academic Calendar",
            "keywords": "first week, fresher, orientation, new student, 100 level"
        },
        {
            "question": "What's the biggest event of the year?",
            "answer": "The Convocation Dinner Night is one of the most anticipated events, hosted by the school. It's a special occasion that students look forward to throughout the year.",
            "category": "Academic Calendar",
            "keywords": "events, convocation, dinner night, school events"
        },
        {
            "question": "Can students leave campus during the week?",
            "answer": "Yes, students can leave and enter the campus with adequate pass documentation. Make sure you follow the proper procedure to get your pass.",
            "category": "Academic Calendar",
            "keywords": "leave campus, exeat, pass, go out"
        },
        
        # CATEGORY 10: DRESS CODE & FASHION
        {
            "question": "What is the dress code for female students?",
            "answer": "Female students are expected to dress modestly: girls must wear hijabs, head covers, or other modest forms of head covering (hijab not compulsory but head covering is required). Some students like Ayanlere Abdullah have shown you can follow dress code while maintaining great fashion!",
            "category": "Dress Code",
            "keywords": "dress code, hijab, head covering, girls, female, modest"
        },
        {
            "question": "What is the dress code for lectures?",
            "answer": "For lectures, students are expected to dress formally. Formal attire is required, ties are needed for specific courses especially GST as a fresher, and presentation days require completely formal look.",
            "category": "Dress Code",
            "keywords": "lecture dress, formal wear, tie, gst, presentation"
        },
        
        # CATEGORY 11: RULES & DISCIPLINE
        {
            "question": "Can male and female students visit each other's hostels?",
            "answer": "No, inter-hostel visitation between male and female students is not allowed. This is part of the university's discipline and moral standards.",
            "category": "Rules & Discipline",
            "keywords": "hostel visitation, visit, boys hostel, girls hostel"
        },
        {
            "question": "Is smoking allowed on campus?",
            "answer": "No, smoking is NOT allowed on campus. The university maintains strict rules against smoking and other harmful substances.",
            "category": "Rules & Discipline",
            "keywords": "smoking, cigarette, weed, drugs, not allowed"
        },
        {
            "question": "What are the penalties for immoral behavior?",
            "answer": "Immoral behavior attracts penalties depending on the severity of the offense. The university takes disciplinary matters seriously. Serious offenses can lead to suspension or expulsion.",
            "category": "Rules & Discipline",
            "keywords": "punishment, suspension, expulsion, discipline, penalties"
        },
        {
            "question": "Can students organize parties?",
            "answer": "Parties that are not authorized by the school are not allowed on campus. However, the school organizes official events and programs for student entertainment.",
            "category": "Rules & Discipline",
            "keywords": "party, parties, events, unauthorized"
        },
        
        # CATEGORY 12: OPPORTUNITIES
        {
            "question": "Can I do side business on campus?",
            "answer": "Yes! Students are allowed to run side businesses. You can advertise your services or products on the school group (with proper approval). Many students sell food, offer laundry services, and other legitimate businesses.",
            "category": "Opportunities",
            "keywords": "business, side hustle, selling, entrepreneurship, money"
        },
        {
            "question": "Are there student jobs available?",
            "answer": "The university may have opportunities for students to work as library assistants, departmental representatives, or other campus roles. Check with your department and Student Affairs.",
            "category": "Opportunities",
            "keywords": "student job, work, employment, campus job"
        },
        {
            "question": "Are there debates and competitions?",
            "answer": "Yes! There are occasional debates across departments, intellectual activities, and inter-departmental competitions that students can participate in.",
            "category": "Opportunities",
            "keywords": "debate, competition, quiz, contest, departmental"
        },
        
        # CATEGORY 13: STUDENT TIPS & ADVICE
        {
            "question": "What advice would you give to freshers?",
            "answer": "Make use of every opportunity the school offers (scholarships, events, training), attend lectures regularly, join positive groups like MSSN and departmental associations, participate in school events, network with seniors and lecturers, apply for scholarships, and manage your time wisely between academics and social life.",
            "category": "Student Tips",
            "keywords": "advice, tips, fresher, new student, success"
        },
        {
            "question": "What should I avoid as a student?",
            "answer": "Avoid: missing classes regularly, procrastination, exam malpractice (serious consequences!), negative peer pressure, financial mismanagement, ignoring deadlines, and neglecting your health.",
            "category": "Student Tips",
            "keywords": "avoid, what not to do, mistakes, wrong"
        },
    ]
    
    # Insert all FAQs
    for faq in faqs:
        cursor.execute('''
            INSERT INTO faqs (question, answer, category, keywords)
            VALUES (?, ?, ?, ?)
        ''', (faq['question'], faq['answer'], faq['category'], faq['keywords']))
    
    conn.commit()
    conn.close()
    print(f"✅ Successfully added {len(faqs)} FAQs to the database!")

if __name__ == "__main__":
    print("🚀 Initializing Summit University Helpdesk Database...")
    init_database()
    populate_faqs()
    print("✅ Database setup complete!")

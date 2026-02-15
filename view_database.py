import sqlite3
import os

# Get database path
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, 'database', 'summit_helpdesk.db')

def view_all_faqs():
    """Display all FAQs in the database"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Get total count
    cursor.execute('SELECT COUNT(*) FROM faqs')
    total = cursor.fetchone()[0]
    
    print("=" * 80)
    print(f"📚 SUMMIT UNIVERSITY HELPDESK DATABASE")
    print(f"📊 Total FAQs in database: {total}")
    print("=" * 80)
    print()
    
    # Get all categories
    cursor.execute('SELECT DISTINCT category FROM faqs ORDER BY category')
    categories = [row[0] for row in cursor.fetchall()]
    
    print(f"📁 Categories ({len(categories)}):")
    for cat in categories:
        cursor.execute('SELECT COUNT(*) FROM faqs WHERE category = ?', (cat,))
        count = cursor.fetchone()[0]
        print(f"   • {cat}: {count} questions")
    
    print("\n" + "=" * 80)
    print("📋 ALL QUESTIONS AND ANSWERS:")
    print("=" * 80 + "\n")
    
    # Display all FAQs
    cursor.execute('SELECT id, category, question, answer, keywords FROM faqs ORDER BY category, id')
    faqs = cursor.fetchall()
    
    current_category = ""
    for faq in faqs:
        faq_id, category, question, answer, keywords = faq
        
        # Print category header when it changes
        if category != current_category:
            current_category = category
            print(f"\n{'='*80}")
            print(f"📂 CATEGORY: {category.upper()}")
            print(f"{'='*80}\n")
        
        # Print FAQ
        print(f"ID: {faq_id}")
        print(f"❓ QUESTION: {question}")
        print(f"✅ ANSWER: {answer}")
        print(f"🔑 KEYWORDS: {keywords}")
        print("-" * 80 + "\n")
    
    conn.close()

def search_database(search_term):
    """Search for specific term in database"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    search_term = f"%{search_term}%"
    cursor.execute('''
        SELECT id, category, question, answer FROM faqs 
        WHERE question LIKE ? OR answer LIKE ? OR keywords LIKE ?
    ''', (search_term, search_term, search_term))
    
    results = cursor.fetchall()
    
    print(f"\n🔍 SEARCH RESULTS for '{search_term.strip('%')}':")
    print("=" * 80 + "\n")
    
    if results:
        for result in results:
            faq_id, category, question, answer = result
            print(f"ID: {faq_id} | Category: {category}")
            print(f"❓ {question}")
            print(f"✅ {answer}")
            print("-" * 80 + "\n")
    else:
        print("No results found!")
    
    conn.close()

def view_categories():
    """View all categories and their question counts"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute('''
        SELECT category, COUNT(*) as count 
        FROM faqs 
        GROUP BY category 
        ORDER BY category
    ''')
    
    results = cursor.fetchall()
    
    print("\n📁 DATABASE CATEGORIES:")
    print("=" * 80)
    for category, count in results:
        print(f"   {category}: {count} questions")
    print("=" * 80 + "\n")
    
    conn.close()

def main_menu():
    """Interactive menu"""
    while True:
        print("\n" + "=" * 80)
        print("🎓 SUMMIT UNIVERSITY HELPDESK - DATABASE VIEWER")
        print("=" * 80)
        print("\nWhat would you like to do?")
        print("1. View all FAQs")
        print("2. View categories only")
        print("3. Search database")
        print("4. Exit")
        print()
        
        choice = input("Enter your choice (1-4): ").strip()
        
        if choice == "1":
            view_all_faqs()
            input("\nPress Enter to continue...")
        elif choice == "2":
            view_categories()
            input("\nPress Enter to continue...")
        elif choice == "3":
            search_term = input("\nEnter search term: ").strip()
            if search_term:
                search_database(search_term)
            input("\nPress Enter to continue...")
        elif choice == "4":
            print("\n👋 Goodbye!")
            break
        else:
            print("\n❌ Invalid choice! Please enter 1-4.")

if __name__ == "__main__":
    if not os.path.exists(DB_PATH):
        print("❌ ERROR: Database not found!")
        print(f"Please run 'python init_database.py' first to create the database.")
    else:
        main_menu()

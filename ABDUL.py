from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import sqlite3
import os
from dotenv import load_dotenv
from datetime import datetime
import re
import random
from difflib import SequenceMatcher
import requests

load_dotenv()
app = Flask(__name__)
CORS(app)  

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, 'database', 'summit_helpdesk.db')
GROQ_API_KEY = os.getenv('GROQ_API_KEY')

# Groq Configuration (Simple and Fast!)
if GROQ_API_KEY and GROQ_API_KEY != 'YOUR_GROQ_API_KEY_HERE':
    print(f"✅ Groq API configured successfully")
    GROQ_AVAILABLE = True
else:
    print("⚠️ Warning: Groq API key not configured")
    GROQ_AVAILABLE = False

def get_db_connection():
    """Create a database connection"""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def similarity_score(str1, str2):
    """Calculate similarity between two strings (0-1)"""
    return SequenceMatcher(None, str1.lower(), str2.lower()).ratio()

def get_suggested_questions(limit=10):
    """Get a diverse set of example questions users can ask"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('''
        SELECT question, category FROM faqs 
        WHERE question NOT LIKE '%contact%'
        ORDER BY RANDOM() 
        LIMIT ?
    ''', (limit,))
    
    suggestions = cursor.fetchall()
    conn.close()
    
    return [{'question': s['question'], 'category': s['category']} for s in suggestions]

def extract_keywords(text):
    """Extract meaningful keywords from text"""
    stop_words = {
        'the', 'is', 'are', 'a', 'an', 'how', 'what', 'when', 'where', 'who', 
        'why', 'can', 'do', 'does', 'did', 'i', 'my', 'me', 'you', 'your', 
        'to', 'in', 'on', 'at', 'for', 'with', 'about', 'of', 'and', 'or',
        'there', 'much', 'many', 'some', 'any', 'tell', 'please', 'could',
        'would', 'should', 'like', 'want', 'need', 'know', 'give', 'get',
        'going', 'go', 'gone', 'got', 'have', 'has', 'had', 'be', 'been',
        'was', 'were', 'will', 'would', 'shall', 'should', 'may', 'might',
        'must', 'can', 'could', 'am', 'this', 'that', 'these', 'those'
    }
    
    words = re.findall(r'\b\w+\b', text.lower())
    keywords = [w for w in words if w not in stop_words and len(w) > 2]
    
    return keywords

def create_keyword_variations(keywords):
    """Create variations of keywords (singular/plural, etc.)"""
    variations = set()
    
    for word in keywords:
        variations.add(word)
        
        if word.endswith('s') and len(word) > 3 and not word.endswith('ss'):
            variations.add(word[:-1])
        elif word.endswith('es') and len(word) > 4:
            variations.add(word[:-2])
            variations.add(word[:-1])
        elif word.endswith('ies') and len(word) > 4:
            variations.add(word[:-3] + 'y')
        else:
            variations.add(word + 's')
            
        if word.endswith('ing'):
            variations.add(word[:-3])
    
    return list(variations)

def search_faqs(user_question):
    """Advanced FAQ search with multi-level scoring"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    question_lower = user_question.lower()
    keywords = extract_keywords(user_question)
    
    if not keywords:
        conn.close()
        return []
    
    keyword_variations = create_keyword_variations(keywords)
    
    # Create phrases
    phrases = []
    for i in range(len(keywords) - 1):
        phrases.append(keywords[i] + ' ' + keywords[i + 1])
    for i in range(len(keywords) - 2):
        phrases.append(keywords[i] + ' ' + keywords[i + 1] + ' ' + keywords[i + 2])
    
    cursor.execute('SELECT * FROM faqs')
    all_faqs = cursor.fetchall()
    
    results = []
    
    for faq in all_faqs:
        score = 0
        matched_keywords = 0
        match_quality = 0
        
        question_text = faq['question'].lower()
        answer_text = faq['answer'].lower()
        keywords_text = faq['keywords'].lower()
        
        # Exact match
        if question_lower == question_text:
            score += 500
            matched_keywords += len(keywords)
            match_quality = 100
        
        # High similarity
        elif similarity_score(question_lower, question_text) > 0.8:
            score += 400
            matched_keywords += len(keywords)
            match_quality = 90
        
        # Contains full question
        elif question_lower in question_text or question_lower in keywords_text:
            score += 350
            matched_keywords += len(keywords)
            match_quality = 85
        
        # Medium similarity
        elif similarity_score(question_lower, question_text) > 0.6:
            score += 250
            matched_keywords += len(keywords) * 0.8
            match_quality = 70
        
        # 3-word phrases
        for phrase in [p for p in phrases if len(p.split()) == 3]:
            if phrase in question_text:
                score += 200
                matched_keywords += 3
                match_quality = max(match_quality, 75)
            elif phrase in keywords_text:
                score += 180
                matched_keywords += 3
                match_quality = max(match_quality, 70)
            elif phrase in answer_text:
                score += 60
                matched_keywords += 2
                match_quality = max(match_quality, 50)
        
        # 2-word phrases
        for phrase in [p for p in phrases if len(p.split()) == 2]:
            if phrase in question_text:
                score += 150
                matched_keywords += 2
                match_quality = max(match_quality, 65)
            elif phrase in keywords_text:
                score += 130
                matched_keywords += 2
                match_quality = max(match_quality, 60)
            elif phrase in answer_text:
                score += 50
                matched_keywords += 1
                match_quality = max(match_quality, 40)
        
        # Individual keywords
        for keyword in keywords:
            if keyword in question_text:
                score += 70
                matched_keywords += 1
                match_quality = max(match_quality, 50)
            elif keyword in keywords_text:
                score += 60
                matched_keywords += 1
                match_quality = max(match_quality, 45)
            elif keyword in answer_text:
                score += 20
                match_quality = max(match_quality, 30)
        
        # Keyword variations
        for variation in keyword_variations:
            if variation not in keywords:
                if variation in question_text:
                    score += 40
                    matched_keywords += 0.5
                elif variation in keywords_text:
                    score += 30
                    matched_keywords += 0.5
                elif variation in answer_text:
                    score += 10
        
        # Thresholds
        min_score = 100 if len(keywords) > 3 else 80
        min_keywords_ratio = 0.6
        min_match_quality = 40
        
        required_keyword_matches = max(2, len(keywords) * min_keywords_ratio)
        
        if (score >= min_score and 
            matched_keywords >= required_keyword_matches and 
            match_quality >= min_match_quality):
            results.append((score, match_quality, matched_keywords, faq))
    
    results.sort(key=lambda x: (x[0], x[1]), reverse=True)
    top_results = [(faq, score, quality) for score, quality, matches, faq in results[:5]]
    
    conn.close()
    return top_results

def verify_answer_relevance(user_question, faq_answer, faq_question):
    """Verify that FAQ answer is relevant"""
    user_keywords = set(extract_keywords(user_question))
    
    if len(user_keywords) == 0:
        return True
    
    answer_lower = faq_answer.lower()
    faq_question_lower = faq_question.lower()
    
    keywords_in_answer = sum(1 for keyword in user_keywords if keyword in answer_lower)
    keywords_in_faq_question = sum(1 for keyword in user_keywords if keyword in faq_question_lower)
    
    relevance_ratio = (keywords_in_answer + keywords_in_faq_question * 2) / (len(user_keywords) * 3)
    
    # Negative indicators
    negative_indicators = 0
    specific_topics = {
        'fee': ['scholarship', 'hostel', 'courses'],
        'scholarship': ['hostel', 'dress', 'fashion'],
        'hostel': ['fees', 'courses', 'admission'],
        'course': ['hostel', 'fees', 'dress'],
        'admission': ['hostel', 'dress', 'fashion'],
    }
    
    for topic, unrelated in specific_topics.items():
        if topic in user_keywords:
            for unrelated_word in unrelated:
                if unrelated_word in answer_lower and unrelated_word not in user_keywords:
                    negative_indicators += 1
    
    if negative_indicators > 2:
        return False
    
    return relevance_ratio >= 0.35

def get_groq_response(user_question, context=""):
    """Get response from Groq AI with automatic model fallback"""
    if not GROQ_AVAILABLE:
        return None
    
    try:
        # Groq API endpoint
        url = "https://api.groq.com/openai/v1/chat/completions"
        
        headers = {
            "Authorization": f"Bearer {GROQ_API_KEY}",
            "Content-Type": "application/json"
        }
        
        # Create prompt with context
        system_prompt = f"""You are a helpful AI assistant for Summit University Offa, Nigeria.

CONTEXT ABOUT SUMMIT UNIVERSITY:
{context}

INSTRUCTIONS:
- Provide accurate, friendly answers in 2-4 sentences
- If you don't have specific information, acknowledge it honestly
- Always suggest contacting the university for the most current details

Be conversational and helpful!"""

        # Try multiple models in order of preference
        models_to_try = [
            "llama-3.3-70b-versatile",
            "mixtral-8x7b-32768",
            "llama3-70b-8192",
            "gemma2-9b-it"
        ]
        
        for model in models_to_try:
            try:
                payload = {
                    "model": model,
                    "messages": [
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": user_question}
                    ],
                    "temperature": 0.3,
                    "max_tokens": 300
                }
                
                response = requests.post(url, headers=headers, json=payload, timeout=10)
                
                if response.status_code == 200:
                    data = response.json()
                    ai_response = data['choices'][0]['message']['content'].strip()
                    
                    # Add contact info if not included
                    if "contact" not in ai_response.lower() and "visit" not in ai_response.lower():
                        ai_response += "\n\nFor more details: 📞 +234 903 802 2757 or visit summituniversity.edu.ng"
                    
                    print(f"✅ Using Groq model: {model}")
                    return ai_response
                else:
                    print(f"⚠️ Model {model} failed with status {response.status_code}")
                    continue  # Try next model
                    
            except Exception as model_error:
                print(f"⚠️ Model {model} error: {str(model_error)[:50]}")
                continue  # Try next model
        
        # If all models failed
        print("❌ All Groq models failed")
        return None
            
    except Exception as e:
        print(f"Groq Error: {e}")
        return None

def log_chat_history(user_question, bot_response, source):
    """Log chat interactions"""
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO chat_history (user_question, bot_response, source)
            VALUES (?, ?, ?)
        ''', (user_question, bot_response, source))
        conn.commit()
        conn.close()
    except Exception as e:
        print(f"Error logging: {e}")

# API Routes
@app.route('/')
def home():
    return render_template('index.html')

@app.route('/api/ask', methods=['POST'])
def ask_question():
    """Main endpoint with Groq AI fallback"""
    data = request.get_json()
    user_question = data.get('question', '').strip()
    
    if not user_question:
        return jsonify({
            'success': False,
            'message': 'Please provide a question'
        }), 400
    
    print(f"\n🔍 Processing: {user_question}")
    
    # STAGE 1: Search FAQs
    faq_results = search_faqs(user_question)
    
    if faq_results and len(faq_results) > 0:
        best_match, score, quality = faq_results[0]
        
        print(f"📊 Best match - Score: {score}, Quality: {quality}")
        
        # Verify relevance
        is_relevant = verify_answer_relevance(
            user_question, 
            best_match['answer'],
            best_match['question']
        )
        
        if is_relevant and score >= 80:
            print(f"✅ Using FAQ answer")
            
            response_text = best_match['answer']
            
            similar_questions = []
            if len(faq_results) > 1:
                for faq, s, q in faq_results[1:4]:
                    similar_questions.append({
                        'question': faq['question'],
                        'category': faq['category']
                    })
            
            log_chat_history(user_question, response_text, 'FAQ Database')
            
            return jsonify({
                'success': True,
                'answer': response_text,
                'similar_questions': similar_questions,
                'timestamp': datetime.now().isoformat()
            })
        else:
            print(f"⚠️ Match not relevant enough")
    else:
        print(f"❌ No FAQ match")
    
    # STAGE 2: Try Groq AI
    if GROQ_AVAILABLE:
        print(f"🤖 Asking Groq AI...")
        
        # Get relevant context
        conn = get_db_connection()
        cursor = conn.cursor()
        
        keywords = extract_keywords(user_question)
        if keywords:
            context_query = ' OR '.join([f"keywords LIKE '%{kw}%'" for kw in keywords[:5]])
            cursor.execute(f'SELECT answer FROM faqs WHERE {context_query} LIMIT 10')
        else:
            cursor.execute('SELECT answer FROM faqs LIMIT 10')
        
        context_faqs = cursor.fetchall()
        conn.close()
        
        context = " ".join([faq['answer'] for faq in context_faqs])
        groq_response = get_groq_response(user_question, context)
        
        if groq_response:
            print(f"✅ Groq AI responded")
            
            log_chat_history(user_question, groq_response, 'Groq AI')
            
            suggestions = get_suggested_questions(5)
            
            return jsonify({
                'success': True,
                'answer': groq_response,
                'suggested_questions': [s['question'] for s in suggestions],
                'timestamp': datetime.now().isoformat()
            })
        else:
            print(f"❌ Groq AI failed")
    
    # STAGE 3: Show suggestions
    print(f"📋 Showing suggestions")
    suggestions = get_suggested_questions(10)
    
    helpful_message = """Here are some questions I can answer for you:

"""
    
    for i, suggestion in enumerate(suggestions, 1):
        helpful_message += f"{i}. {suggestion['question']}\n"
    
    helpful_message += """\nFor more information:
📞 +234 903 802 2757 or +234 806 264 6786
🌐 summituniversity.edu.ng
📍 Dr. Tunji Olagunju Street, Offa, Kwara State"""
    
    log_chat_history(user_question, helpful_message, 'Suggestions')
    
    return jsonify({
        'success': True,
        'answer': helpful_message,
        'suggested_questions': [s['question'] for s in suggestions],
        'timestamp': datetime.now().isoformat()
    })

@app.route('/api/categories', methods=['GET'])
def get_categories():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT DISTINCT category FROM faqs ORDER BY category')
    categories = [row['category'] for row in cursor.fetchall()]
    conn.close()
    return jsonify({'success': True, 'categories': categories})

@app.route('/api/faqs/<category>', methods=['GET'])
def get_faqs_by_category(category):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT question, answer FROM faqs WHERE category = ?', (category,))
    faqs = [{'question': row['question'], 'answer': row['answer']} for row in cursor.fetchall()]
    conn.close()
    return jsonify({'success': True, 'category': category, 'faqs': faqs})

@app.route('/api/health', methods=['GET'])
def health_check():
    return jsonify({
        'success': True,
        'status': 'running',
        'message': 'Summit University Helpdesk API is running',
        'groq_configured': GROQ_AVAILABLE
    })

if __name__ == '__main__':
    print("=" * 80)
    print("🚀 SUMMIT UNIVERSITY AI HELPDESK - POWERED BY GROQ")
    print("=" * 80)
    print("📍 API: http://127.0.0.1:5000")
    print("🤖 Groq AI: Lightning fast and free!")
    print("=" * 80)
    app.run(debug=True, host='0.0.0.0', port=5000)
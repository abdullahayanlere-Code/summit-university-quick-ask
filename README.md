# Summit University AI Helpdesk

AI-powered chatbot to help students get quick, accurate answers about Summit University Offa, Nigeria.

![Python](https://img.shields.io/badge/Python-3.9+-blue)
![Flask](https://img.shields.io/badge/Flask-3.0+-green)
![JavaScript](https://img.shields.io/badge/JavaScript-ES6+-yellow)

## 🎯 Features

- **Advanced Search Algorithm** - Multi-level scoring with intelligent keyword matching
- **AI Fallback** - Powered by Groq API for questions not in the database
- **Smart Suggestions** - Shows numbered alternative questions when no match found
- **Modern UI** - Clean, responsive chat interface with glassmorphism design
- **50+ FAQs** - Comprehensive database covering campus life, fees, admissions, scholarships, and more

## 🛠️ Tech Stack

**Backend:**
- Python 3.9+
- Flask (REST API)
- SQLite (Database)
- Groq API (AI fallback with Llama 3.3)

**Frontend:**
- HTML5
- CSS3 (Modern glassmorphism design)
- Vanilla JavaScript (Async/await, DOM manipulation)

**Key Features:**
- Multi-level search scoring (8 scoring levels)
- Fuzzy matching for similar questions
- 2-word and 3-word phrase detection
- Automatic singular/plural keyword variations
- Relevance verification system
- Negative indicator detection

## 🚀 Local Setup

### Prerequisites
- Python 3.9 or higher
- pip (Python package manager)
- A Groq API key (free at https://console.groq.com/)

### Installation Steps

1. **Clone the repository**
```bash
   git clone https://github.com/YOUR_USERNAME/summit-university-helpdesk.git
   cd summit-university-helpdesk
```

2. **Install Python dependencies**
```bash
   cd summit_helpdesk_backend
   pip install -r requirements.txt
```

3. **Set up environment variables**
   
   Create a `.env` file in the `summit_helpdesk_backend` folder:
```
   GROQ_API_KEY=your_groq_api_key_here
```
   
   Get your free Groq API key at: https://console.groq.com/

4. **Initialize the database**
```bash
   python init_database.py
```
   
   You should see: `✅ Database initialized successfully!`

5. **Start the backend server**
```bash
   python ABDUL.py
```
   
   Server will start at: `http://127.0.0.1:5000`

6. **Open the frontend**
   
   Navigate to the `summit help desk front end` folder and open `homepage.html` in your browser.

## 📁 Project Structure
```
summit-university-helpdesk/
│
├── summit_helpdesk_backend/
│   ├── ABDUL.py                 # Main Flask application
│   ├── init_database.py         # Database initialization script
│   ├── view_database.py         # Database viewer utility
│   ├── requirements.txt         # Python dependencies
│   ├── .env                     # Environment variables (not in repo)
│   ├── .gitignore              # Git ignore rules
│   ├── database/
│   │   └── summit_helpdesk.db  # SQLite database (auto-generated)
│   ├── templates/
│   │   └── index.html          # Test interface
│   └── static/                 # Static assets
│
└── summit help desk front end/
    ├── homepage.html           # Main chat interface
    ├── javascript.js           # Frontend logic
    ├── style.css              # Modern glassmorphism styles
    └── images/                # Images and assets
        ├── Summit front.jpeg
        └── Summit logo.jpeg
```

## 💬 FAQ Database Categories

The system includes 50+ FAQs across these categories:

- **General Information** - About the university, location, contacts
- **Academic Programs** - Courses, colleges, departments
- **Admission Process** - Requirements, procedures, cutoff marks
- **School Fees** - Tuition, acceptance fees, payment methods
- **Scholarships** - Available scholarships, application process
- **Campus Life** - Student activities, hangout spots, network coverage
- **Hostel & Accommodation** - Room capacity, amenities, rules
- **Dress Code & Rules** - Campus regulations, dress requirements
- **Religious Facilities** - Mosque, church attendance policies
- **Student Advice** - Tips for success, making the most of university

## 🔧 How It Works

### Search Algorithm
1. **Keyword Extraction** - Removes stop words, extracts meaningful terms
2. **Variation Generation** - Creates singular/plural forms automatically
3. **Phrase Detection** - Identifies 2-word and 3-word phrases
4. **Multi-Level Scoring** - Assigns confidence scores (0-500 points)
5. **Relevance Verification** - Double-checks answer relevance
6. **Negative Indicators** - Rejects cross-topic contamination

### Response Flow
```
User Question
    ↓
Search FAQ Database (strict matching)
    ↓
Found relevant answer? (score ≥ 80)
    ├─ YES → Return FAQ answer
    └─ NO  → Try Groq AI fallback
              ↓
         AI response available?
              ├─ YES → Return AI answer
              └─ NO  → Show suggested questions
```

## 🤖 AI Configuration

The bot uses Groq API with automatic model fallback:

1. **Primary:** `llama-3.3-70b-versatile` (latest, most capable)
2. **Fallback 1:** `mixtral-8x7b-32768` (fast, reliable)
3. **Fallback 2:** `llama3-70b-8192` (balanced)
4. **Fallback 3:** `gemma2-9b-it` (lightweight)

If a model is unavailable, it automatically tries the next one.

## 🎓 Use Cases

**Perfect for:**
- **Prospective Students** - Learn about admission requirements and programs
- **Current Students** - Quick answers about fees, scholarships, campus life
- **Parents** - Get information about the university facilities and policies
- **Freshers** - Navigate campus rules, hostel information, and dress codes
- **International Students** - Understand university culture and practices

## 🧪 Testing the Database

View all FAQs in the database:
```bash
python view_database.py
```

This opens an interactive menu where you can:
- View all FAQs
- Search the database
- View categories
- Browse by category

## 🚧 Future Roadmap

- [ ] Deploy to production (Render for backend, Vercel for frontend)
- [ ] Add user authentication and personalized chat history
- [ ] Implement voice input/output capabilities
- [ ] Multi-language support (Yoruba, Hausa, Igbo)
- [ ] Mobile app version (React Native)
- [ ] Admin dashboard for FAQ management
- [ ] Analytics dashboard for common questions
- [ ] Integration with university portal

## 🐛 Troubleshooting

**Server won't start:**
- Check if port 5000 is already in use
- Verify Python version: `python --version` (should be 3.9+)
- Ensure all dependencies are installed: `pip install -r requirements.txt`

**Database errors:**
- Delete existing database and run `python init_database.py` again
- Check database folder permissions

**API errors:**
- Verify your Groq API key in `.env` file
- Check API key is valid at https://console.groq.com/
- Ensure no spaces around the `=` in `.env`

**Frontend not connecting:**
- Check that backend server is running at `http://127.0.0.1:5000`
- Verify the API_URL in `javascript.js` is correct
- Check browser console for CORS errors

## 👨‍💻 Author

**Ayanlere Abdullah**

Computer Science Student | Building in Public

This project was built as part of my journey learning:
- Backend development with Python/Flask
- Frontend development with modern JavaScript
- AI integration and API management
- Database design and optimization
- Full-stack development workflows

Connect with me:
- LinkedIn: [https://www.linkedin.com/in/ayanlere-abdullah-94a854370/?lipi=urn%3Ali%3Apage%3Ad_flagship3_profile_view_base_contact_details%3B5d1B6tuDQQOkykblSWhWrw%3D%3D]
- GitHub: [https://github.com/abdullahayanlere-Code]

## 📝 Development Journey

Built over 6 days while learning:
- Advanced search algorithms and scoring systems
- Async JavaScript and DOM manipulation
- REST API design and implementation
- AI model integration and fallback strategies
- Modern CSS (glassmorphism, animations)
- Error handling and edge cases

Read the full development journey on LinkedIn: [https://www.linkedin.com/posts/ayanlere-abdullah-94a854370_buildinpublic-learninpublic-python-share-7426394944300404736-6wS-?utm_source=share&utm_medium=member_desktop&rcm=ACoAAFv2VUoBTuUqkRndbTGmioKHbg0Zm6hhdng]

## 🙏 Acknowledgments

- **Summit University Offa** - For inspiration and being an amazing learning environment
- **Groq** - For providing free, fast AI API access
- **The #BuildInPublic Community** - For support and encouragement
- **Flask & Python Community** - For excellent documentation

## 📄 License

This project is open source and available for educational purposes.

## 🤝 Contributing

This is a learning project, but suggestions and feedback are welcome!

If you'd like to contribute:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## ⭐ Support

If you find this project helpful or interesting:
- Give it a star on GitHub
- Share it with others
- Provide feedback or suggestions

---

**Built with ❤️ for Summit University students**

*Progress over perfection, always.*
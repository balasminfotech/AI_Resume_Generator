# 🤖 AI Resume & Cover Letter Generator

An AI-powered Resume & Cover Letter Generator built using **Python**, **LangChain**, and **Google Gemini**.

This application generates professional career documents including:

- 📄 ATS-Friendly Resume Summary
- 💼 Professional Cover Letter
- 🔗 LinkedIn Headline
- ❓ Top Interview Questions
- 🚀 Recommended Skills

---

# Features

- Generate AI-powered Resume Summary
- Generate Professional Cover Letter
- Generate LinkedIn Headline
- Generate Top Interview Questions
- Recommend Additional Skills
- Input Validation
- Logging
- Modular Project Structure
- Environment Variable Support
- Production Ready

---

# Technologies Used

- Python 3.13
- LangChain
- Google Gemini API
- python-dotenv

---

# Project Structure

```text
AI_Resume_Generator/
│
├── config/
│   ├── __init__.py
│   └── config.py
│
├── logs/
│   └── app.log
│
├── output/
│   ├── resume_summary.txt
│   ├── cover_letter.txt
│   ├── linkedin.txt
│   ├── interview_questions.txt
│   └── recommended_skills.txt
│
├── parser/
│   └── output_parser.py
│
├── prompts/
│   └── resume_prompt.py
│
├── services/
│   ├── generator.py
│   └── llm_service.py
│
├── utils/
│   ├── validator.py
│   ├── logger.py
│   └── __init__.py
│
├── screenshots/
│
├── .env.example
├── .gitignore
├── app.py
├── README.md
├── LICENSE
└── requirements.txt
```

---

# Installation

Clone the repository

```bash
git clone https://github.com/balasminfotech/AI_Resume_Generator.git
```

Move into the project directory

```bash
cd AI_Resume_Generator
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# Environment Variables

Create a `.env` file.

```env
GOOGLE_API_KEY=YOUR_GOOGLE_API_KEY
```

---

# Run the Application

```bash
python app.py
```

---

# Sample Output

```text
============================================================
       AI Resume & Cover Letter Generator
============================================================

Enter Name              : Balasubramanian
Enter Experience        : 6.6 Years
Enter Skills            : Python, Django, FastAPI, Azure
Enter Target Role       : AI Engineer

Documents Generated Successfully
```

---

# Screenshots

Add screenshots inside the `screenshots` folder.

Suggested screenshots:

- Project Structure
- Console Output
- Generated Output Files
- Generated Resume Summary

---

# Learning Outcomes

This project demonstrates:

- Prompt Engineering
- LangChain PromptTemplate
- Google Gemini Integration
- Python OOP
- File Handling
- Logging
- Input Validation
- Exception Handling
- Modular Project Architecture

---

# Future Improvements

- Streamlit Web Interface
- PDF Resume Export
- DOCX Export
- Multiple Resume Templates
- Email Integration
- Multi-language Support

---

# License

This project is licensed under the MIT License.

---

# Author

**Balasubramanian V**

Python Developer | AI Engineer (Learning)

GitHub:
https://github.com/balasminfotech
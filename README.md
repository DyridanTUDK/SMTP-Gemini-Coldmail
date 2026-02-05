# AI Internship Email Automation (CSV → Gemini → Gmail SMTP)

A Python automation tool that sends **personalized internship application emails at scale**.

It reads company contacts from a CSV file, uses **Gemini AI** to generate custom emails based on your CV and the role, logs everything in the terminal, and sends each email via **Gmail SMTP** with your CV attached.

Built for learning, demos, and content creation — not for spamming.

---

## ✨ Features

- 📄 Reads contacts from a CSV file
- 🤖 Uses Gemini AI to generate role-specific emails
- 🧠 Summarizes your CV once and reuses it (token efficient)
- 📬 Sends emails via Gmail SMTP
- 📎 Automatically attaches your CV (PDF)
- 🖥 Logs generated emails directly in the terminal
- ⏳ Built-in delay to avoid rate limits
- ✅ Simple, hackable Python structure

---

## 🗂 Project Structure

project/
│
├─ contacts.csv
├─ cv.pdf
├─ main.py
├─ .env
└─ README.md


---

## 🧰 Requirements

- Python 3.10+
- A Gmail account (with App Password enabled)
- Gemini API key
- Internet connection

Python packages:

- google-genai
- python-dotenv

---

## 📦 Installation

Clone the repo, then install dependencies:

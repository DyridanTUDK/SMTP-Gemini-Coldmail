import csv
import smtplib
import ssl
import os
from email.message import EmailMessage
from dotenv import load_dotenv
from google import genai

load_dotenv()

GMAIL_ADDRESS = os.getenv("GMAIL_ADDRESS")
GMAIL_APP_PASSWORD = os.getenv("GMAIL_APP_PASSWORD")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

CSV_PATH = "contacts.csv"
CV_PATH = "cv.pdf"

# Gemini setup
client = genai.Client()



# Read CV text (simple version: assumes text PDF)
def load_cv():
    try:
        with open(CV_PATH, "rb") as f:
            return f.read().decode(errors="ignore")
    except:
        return "Computer Science student with experience in Python, web development, and automation."


CV_TEXT = load_cv()


def generate_email(name, position, description):
    prompt = f"""
You are helping a Computer Science student apply for internships.

Here is the student's CV:

{CV_TEXT}

Write a short professional email for this role:

Company contact: {name}
Role: {position}
Role description: {description}

Rules:
- Between 100–150 words
- Mention 1–2 specific skills from CV relevant to the role
- Explain what the student can uniquely contribute
- Polite and motivated tone
- End with "Best regards"
- No emojis
"""

    response = client.models.generate_content(
    model="gemini-3-flash-preview", contents=prompt
    )
    return response.text.strip()


def send_email(to_email, subject, body):
    msg = EmailMessage()
    msg["From"] = GMAIL_ADDRESS
    msg["To"] = to_email
    msg["Subject"] = subject
    msg.set_content(body)

    # Attach CV
    with open(CV_PATH, "rb") as f:
        cv_data = f.read()

    msg.add_attachment(
        cv_data,
        maintype="application",
        subtype="pdf",
        filename="CV.pdf"
    )

    context = ssl.create_default_context()

    with smtplib.SMTP_SSL("smtp.gmail.com", 465, context=context) as server:
        server.login(GMAIL_ADDRESS, GMAIL_APP_PASSWORD)
        server.send_message(msg)


def main():
    with open(CSV_PATH, newline="", encoding="utf-8") as csvfile:
        reader = csv.DictReader(csvfile)

        for i, row in enumerate(reader, start=1):
            name = row["name"]
            email = row["email"]
            position = row["position"]
            description = row["description"]

            print("\n" + "=" * 60)
            print(f"Generating email #{i} → {email}")

            body = generate_email(name, position, description)

            # 🔥 TERMINAL LOGGING
            print("\n----- GENERATED EMAIL -----\n")
            print(body)
            print("\n---------------------------\n")

            subject = f"Application for {position}"

            send_email(email, subject, body)

            print(f"Email #{i} sent ✅")


if __name__ == "__main__":
    main()

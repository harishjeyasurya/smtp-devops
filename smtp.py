import csv
import os
import smtplib


HOST = "smtp.gmail.com"
PORT= 587

FROM_EMAIL="24cs076@kpriet.ac.in"

PASSWORD= os.getenv("EMAIL_PASSWORD")
TO_EMAIL= [ ]
with open("emails.csv", newline="") as file:
    reader = csv.reader(file)
    next(reader)  

    for row in reader:
        if row and len(row) > 0 and row[0].strip():
            TO_EMAIL.append(row[0].strip())

MESSAGE = """Subject: Test Email
Hello .This is a test email sent from a Python script By Using Docker.
"""
smtp = smtplib.SMTP(HOST, PORT)
status_code, response = smtp.ehlo()
print(f"[*] Echoing the response:{status_code} {response}")

status_code, response = smtp.starttls()
print(f"[*] Starting TLS Connection: {status_code} {response}")

status_code, response = smtp.login(FROM_EMAIL, PASSWORD)
print(f"[*] Logging in: {status_code} {response}")

smtp.sendmail(FROM_EMAIL, TO_EMAIL, MESSAGE)
print("[*] Email sent successfully!")

smtp.quit()
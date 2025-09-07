
print("RUNNING LATEST VERSION OF THE CODE")
import os
import smtplib
import logging
from email.message import EmailMessage
from flask import Flask, request, render_template, redirect, url_for, flash
from datetime import datetime
from dotenv import load_dotenv

load_dotenv(override=True)

app = Flask(__name__)
app.config['SECRET_KEY'] = 'a super secret key'

# --- Logging Configuration ---
LOG_FILE = "requests.txt"
logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format='%(asctime)s.%(msecs)03dZ - %(message)s',
    datefmt='%Y-%m-%dT%H:%M:%S'
)
# --- Configuration ---
# Hardcoded manager email for receiving approval requests.
LOG_FILE = "requests.txt"

# --- Email Configuration (to be set as environment variables) ---
# It's recommended to use an App Password for Gmail if 2FA is enabled.
GMAIL_USER = os.environ.get('GMAIL_USER')
GMAIL_PASS = os.environ.get('GMAIL_PASS')

def send_email(to_addr, subject, body):
    """Sends an email using Gmail SMTP."""
    if not GMAIL_USER or not GMAIL_PASS:
        print("Email credentials not set. Skipping email.")
        return

    msg = EmailMessage()
    msg.set_content(body)
    msg['Subject'] = subject
    msg['From'] = GMAIL_USER
    msg['To'] = to_addr

    try:
        print(f"Attempting to log in with user: {GMAIL_USER} and pass: {GMAIL_PASS}")
        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as server:
            server.login(GMAIL_USER, GMAIL_PASS)
            server.send_message(msg)
            print(f"Email sent to {to_addr}")
    except Exception as e:
        print(f"Failed to send email: {e}")


@app.route('/')
def index():
    """Serves the main expense submission form."""
    return render_template('index.html')

@app.route('/submit', methods=['POST'])
def submit():
    """
    Handles form submission and executes the core automation logic.
    This endpoint acts as the "trigger" in our ServiceNow-inspired workflow.
    """
    amount = float(request.form['amount'])
    reason = request.form['reason']
    user_email = request.form['email']
    print(f"Email from form: '{user_email}'")

    # --- Core Workflow Logic (mimics Flow Designer's conditional actions) ---
    if amount < 100:
        # Action: Auto-approve
        status = "Auto-Approved"
        log_entry = f"Request: ${amount}, {reason}, {user_email}, Status: {status}"
        logging.info(log_entry)
        
        # Action: Send confirmation email to user
        subject = f"Your Expense Request for ${amount} has been Approved"
        body = f"""Hi,

Your expense request for '{reason}' with an amount of ${amount} has been automatically approved.

Thank you."""
        print(f"Sending approval email to: {user_email}")
        send_email(user_email, subject, body)
    else:
        # Action: Request manager approval
        status = "Pending Manager Approval"
        log_entry = f"Request: ${amount}, {reason}, {user_email}, Status: {status}"
        logging.info(log_entry)

        # Action: Send notification email to manager
        subject = f"Expense Approval Required for ${amount}"
        body = f"""Hi Manager,

A new expense request requires your approval:

- User: {user_email}
- Amount: ${amount}
- Reason: {reason}

Please reply to this email with 'Approve' or 'Reject'."""
        print(f"Sending approval email to: {user_email}")
        send_email(user_email, subject, body)

    flash('Your request has been submitted successfully!', 'success')
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)

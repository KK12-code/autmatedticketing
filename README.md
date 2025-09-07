
# Expense Approval Automation Tool

This is a simple, no-code expense approval automation tool inspired by ServiceNow's Flow Designer. It is designed to demonstrate an understanding of enterprise workflow automation concepts (triggers, conditions, actions, logging) using a minimal tech stack.

The tool provides a web interface for submitting expense requests and automates the approval process based on the expense amount.

## Features

- **Expense Submission Form**: A clean web form to submit requests (Amount, Reason, User Email).
- **Conditional Workflow Logic**:
    - **Auto-Approval**: Expenses under $100 are automatically approved.
    - **Manager Approval**: Expenses $100 or greater are sent to a manager for manual approval.
- **Email Notifications**: The system sends emails for auto-approvals (to the user) and manager approvals (to the manager).
- **Workflow Logging**: Every request and action is logged to a `requests.txt` file, mimicking a workflow audit trail.
- **Log Viewer**: A `/logs` page displays the entire history of requests for easy tracking.

## Tech Stack

- **Backend**: Python (Flask)
- **Frontend**: HTML, Vanilla CSS (no frameworks)
- **Email**: Python's `smtplib` with Gmail SMTP
- **Deployment**: Heroku

---

## Local Setup and Execution

### 1. Prerequisites

- Python 3.x installed.
- `pip` for package management.

### 2. Installation

1.  **Clone the repository or download the files.**

2.  **Create and activate a virtual environment (recommended):**
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    # On Windows, use: venv\Scripts\activate
    ```

3.  **Install the required packages:**
    ```bash
    pip install -r requirements.txt
    ```

### 3. Configure Gmail SMTP Credentials

This application uses Gmail to send emails. You must configure your Gmail email and an **App Password**.

1.  **Generate an App Password for Gmail:**
    - Go to your Google Account settings: [myaccount.google.com](https://myaccount.google.com/)
    - Navigate to **Security**.
    - Enable **2-Step Verification**.
    - Under "Signing in to Google," click on **App passwords**.
    - Select "Mail" for the app and "Other (Custom name)" for the device. Name it something like "FlaskExpenseApp".
    - Google will generate a 16-character password. **Copy this password.**

2.  **Set Environment Variables:**
    Set the following environment variables in your terminal session before running the app.

    ```bash
    export GMAIL_USER="your-email@gmail.com"
    export GMAIL_PASS="your-16-character-app-password"
    ```
    *Note: Do not store these credentials directly in the code.*

### 4. Run the Application

With the environment variables set and packages installed, run the Flask app:

```bash
flask run
```

The application will be available at `http://127.0.0.1:5000`.

---

## Heroku Deployment

### 1. Prerequisites

- A free Heroku account.
- The Heroku CLI installed and logged in (`heroku login`).
- `git` installed.

### 2. Deployment Steps

1.  **Initialize a Git repository in the project folder:**
    ```bash
    git init
    git add .
    git commit -m "Initial commit"
    ```

2.  **Create a new Heroku application:**
    ```bash
    heroku create your-unique-app-name
    # If you omit the name, Heroku will generate one for you.
    ```

3.  **Configure Heroku Environment Variables:**
    Set the same Gmail credentials as config vars in your Heroku app settings.

    ```bash
    heroku config:set GMAIL_USER="your-email@gmail.com"
    heroku config:set GMAIL_PASS="your-16-character-app-password"
    ```

4.  **Deploy the code to Heroku:**
    ```bash
    git push heroku main
    ```

5.  **Open the application in your browser:**
    ```bash
    heroku open
    ```

### Heroku Quirks

- **Ephemeral Filesystem**: Heroku's filesystem is temporary. This means the `requests.txt` log file will be **reset** whenever the dyno restarts (which happens about once every 24 hours). For a demo, this is acceptable. You can download the log file if needed before it resets, or simply demonstrate the logging by making new requests.
- **Free Tier Sleep**: Heroku's free dynos sleep after 30 minutes of inactivity. The first request after a period of sleep may take a few extra seconds.

---

## How to Test

### Test Case 1: Expense Under $100 (Auto-Approval)

1.  Open the application.
2.  Enter an amount less than 100 (e.g., `50`).
3.  Fill in a reason (e.g., "Team Lunch") and your email address.
4.  Click **Submit Request**.
5.  **Expected Result**:
    - You will be redirected to the `/logs` page.
    - The top log entry will show `Status: Auto-Approved`.
    - You will receive an email confirming your expense was approved.

### Test Case 2: Expense $100 or More (Manager Approval)

1.  Go back to the main page.
2.  Enter an amount of 100 or more (e.g., `150`).
3.  Fill in a reason (e.g., "Travel for Conference") and your email address.
4.  Click **Submit Request**.
5.  **Expected Result**:
    - You will be redirected to the `/logs` page.
    - The top log entry will show `Status: Pending Manager Approval`.
    - An email will be sent to the hardcoded manager email (`manager@example.com`) with the request details, asking for approval.

## Sample `requests.txt` Output

After running the two test cases above, the `requests.txt` file would look like this (timestamps will vary):

```
2025-09-07T10:30:00.123456 - Request: $50.0, Team Lunch, user@example.com, Status: Auto-Approved
2025-09-07T10:32:15.654321 - Request: $150.0, Travel for Conference, user@example.com, Status: Pending Manager Approval
```

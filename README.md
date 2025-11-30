# Flask Contact Form with Email Integration

A clean, responsive contact form built with **Flask**, **Bootstrap 5**, and **Python**. This application accepts user input (Name, Email, Phone, Message) and automatically sends an email notification to the site administrator using Gmail's SMTP server.

## 🚀 Features

* **Backend:** Built with Flask (Python).
* **Frontend:** Styled with Bootstrap 5 (Custom "Material Design" look).
* **Email:** Uses Python's `smtplib` to send emails via Gmail.
* **Feedback:** Displays a success message upon form submission.

## 🛠️ Prerequisites

Before running this project, ensure you have Python installed. You will also need to install Flask.

```bash
pip install flask


⚙️ Configuration (Important!)
To make the email functionality work, you need to update the credentials in main.py.

⚠️ WARNING: Never upload your real password or App Password to a public GitHub repository. If you fork this, use Environment Variables.

Open main.py.

Locate the configuration section:

Python

OWN_EMAIL = "your_email@gmail.com"
OWN_PASSWORD = "xkwd vsvs roro zpzp" 
Replace the email with your Gmail address.

Replace the password with your Google App Password (see instructions below).

🔑 How to Generate a Google App Password
You cannot use your regular Gmail password for code. You must generate a specific 16-character "App Password".

Go to your Google Account Security Page.

Enable 2-Step Verification:

Look for "2-Step Verification" (under the "How you sign in to Google" section).

If it is OFF, turn it ON. You cannot get an App Password without this.

Generate the Password:

Once 2FA is on, go to the search bar at the top of the Google Account page.

Search for "App Passwords".

Click on the result.

Give the app a name (e.g., "Flask Contact Form") and click Create.

Copy the Code:

Google will show you a 16-character code (e.g., abcd efgh ijkl mnop).

Copy this code and paste it into the OWN_PASSWORD variable in main.py.

🏃‍♂️ How to Run
Clone the repository:

Bash

git clone [https://github.com/YOUR_USERNAME/REPO_NAME.git](https://github.com/YOUR_USERNAME/REPO_NAME.git)
Navigate to the project directory.

Run the application:

Bash

python main.py
Open your browser and go to: http://127.0.0.1:5000
from flask import Flask, render_template, request
import smtplib

app = Flask(__name__)

EMAIL = "INSERT YOUR EMAIL"
PASSWORD = "GET YOUR APP PASSWORD FROM ACCOUNT MANAGEMENT"


@app.route("/", methods=["GET","POST"])
def contact():
    if request.method == "POST":
        data = request.form

        name = data["username"]
        email = data["email"]
        phone = data["phone"]
        message = data["message"]

        email_message = f"Subject:New Contact Form Submission\n\nName: {name}\nEmail: {email}\nPhone: {phone}\nMessage: {message}"

        try:
            with smtplib.SMTP("smtp.gmail.com", port=587) as connection:
                connection.starttls()
                connection.login(user=EMAIL, password=PASSWORD)
                connection.sendmail(
                    from_addr = EMAIL,
                    to_addrs="TYPE SENDER'S EMAIL ADDRESS HERE",
                    msg=email_message,
                )
            print("Successfully sent email!")

            return render_template("contact.html", msg_sent=True)
        except Exception as e:
            print(f"Error sending email: {e}")
        return render_template("contact.html", msg_sent=False)
    
    return render_template("contact.html", msg_sent=False)

if __name__== "__main__":
    app.run(debug=True)

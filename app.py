from flask import Flask, render_template, request, redirect
import urllib.parse, os
import smtplib
from email.mime.text import MIMEText
from datetime import datetime
app = Flask(__name__,static_folder='static')


# ---------------- EMAIL CONFIG ----------------


SENDER_EMAIL = os.environ.get("SENDER_EMAIL")
SENDER_PASSWORD = os.environ.get("SENDER_PASSWORD")
OWNER_EMAIL = os.environ.get("OWNER_EMAIL")
# OWNER_EMAIL = "rdfs2026@gmail.com"          # CHANGE THIS
# SENDER_EMAIL = "rdfs2026@gmail.com"          # CHANGE THIS
# SENDER_PASSWORD = "cvzq mlaw opam rykc"        # CHANGE THIS
OWNER_WHATSAPP = "918275068637"                # CHANGE THIS


def send_email(name, phone, email, program, message):
    try:
        body = f"""
New Enquiry Received 🚨

Name: {name}
Phone: {phone}
Email: {email}
Program: {program}
Message: {message}
"""

        msg = MIMEText(body)
        msg["Subject"] = "New Dance Studio Enquiry"
        msg["From"] = SENDER_EMAIL
        msg["To"] = OWNER_EMAIL

        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.ehlo()
        server.starttls()
        server.login(SENDER_EMAIL, SENDER_PASSWORD)
        server.sendmail(SENDER_EMAIL, OWNER_EMAIL, msg.as_string())
        server.quit()

        return True

    except Exception as e:
        print("EMAIL ERROR ❌:", e)
        return False



@app.route("/")
def index():
    return render_template("index.html")


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        name = request.form.get("name")
        phone = request.form.get("phone")
        email = request.form.get("email")
        program = request.form.get("program")
        message = request.form.get("message")

        # 1️⃣ Send Email to Owner
        send_email(name, phone, email, program, message)

        # 2️⃣ Prepare WhatsApp Message
        whatsapp_text = f"""
📩 New Enquiry – Raj Fitness Dance Studio (Amravati)
Name: {name}
Phone: {phone}
Email: {email}
Program: {program}
Message: {message}
"""
        encoded_text = urllib.parse.quote(whatsapp_text)

        whatsapp_url = f"https://wa.me/{OWNER_WHATSAPP}?text={encoded_text}"

        # 3️⃣ Redirect to WhatsApp
        return redirect(whatsapp_url)

    return render_template("contact.html")


@app.route("/services")
def services():
    return render_template("services.html")


@app.route("/instructors")
def instructors():
    return render_template("instructors.html")


@app.route("/gallery")
def gallery():
    return render_template("gallery.html")

@app.route("/privacy-policy")
def privacy_policy():
    return render_template(
        "privacy-policy.html",
        year=datetime.now().year
    )

@app.route("/terms-of-service")
def terms_of_service():
    return render_template(
        "terms-of-service.html",
        year=datetime.now().year
    )

if __name__ == "__main__":
    app.run(debug=True)

# Favicon Route

    from flask import send_from_directory

    @app.route('/favicon.ico')
    def favicon():
        return send_from_directory(
            directory='static',
            path='favicon.ico',
            mimetype='image/vnd.microsoft.icon'
        )

# if __name__ == "__main__":
#     port = int(os.environ.get("PORT", 5000))
#     app.run(host="0.0.0.0", port=port)
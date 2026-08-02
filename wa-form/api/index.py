from flask import Flask, render_template, request, jsonify
from email.mime.text import MIMEText
from dotenv import load_dotenv
import smtplib
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

app = Flask(
    __name__,
    template_folder=os.path.join(BASE_DIR, "templates"),
    static_folder=os.path.join(BASE_DIR, "static"),
)

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/submit", methods=["POST"])
def submit():

    nomor = request.form.get("nomor", "").strip()

    if nomor == "":
        return jsonify({
            "success": False,
            "message": "Nomor WhatsApp wajib diisi."
        }), 400

    EMAIL_ADDRESS = os.getenv("EMAIL_ADDRESS")
    EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")
    RECEIVER_EMAIL = os.getenv("RECEIVER_EMAIL")

    if not EMAIL_ADDRESS:
        return jsonify({
            "success": False,
            "message": "EMAIL_ADDRESS belum diatur."
        }), 500

    if not EMAIL_PASSWORD:
        return jsonify({
            "success": False,
            "message": "EMAIL_PASSWORD belum diatur."
        }), 500

    if not RECEIVER_EMAIL:
        return jsonify({
            "success": False,
            "message": "RECEIVER_EMAIL belum diatur."
        }), 500

    isi_email = f"""
Ada nomor WhatsApp baru yang masuk dari website.

====================================

Nomor WhatsApp:

{nomor}

====================================

Email ini dikirim otomatis oleh website.
"""

    msg = MIMEText(isi_email, "plain", "utf-8")

    msg["Subject"] = "📱 Nomor WhatsApp Baru"

    msg["From"] = EMAIL_ADDRESS

    msg["To"] = RECEIVER_EMAIL

    try:

        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:

            smtp.login(
                EMAIL_ADDRESS,
                EMAIL_PASSWORD
            )

            smtp.send_message(msg)

        return jsonify({
            "success": True,
            "message": "Nomor WhatsApp berhasil dikirim."
        })

    except smtplib.SMTPAuthenticationError:

        return jsonify({
            "success": False,
            "message": "Login Gmail gagal. Periksa App Password."
        }), 500

    except Exception as e:

        return jsonify({
            "success": False,
            "message": str(e)
        }), 500


# Wajib ada untuk Vercel
app = app


if __name__ == "__main__":
    app.run(debug=True)
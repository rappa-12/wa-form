import smtplib

EMAIL_ADDRESS = "rrapp099@gmail.com"
EMAIL_PASSWORD = "ttmfdoeuhbwknbgx"

try:
    print("Menghubungkan ke Gmail...")

    with smtplib.SMTP_SSL("smtp.gmail.com", 465, timeout=30) as smtp:
        smtp.login(EMAIL_ADDRESS, EMAIL_PASSWORD)

    print("Berhasil login ke Gmail!")

except Exception as e:
    print("ERROR:")
    print(repr(e))
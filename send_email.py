import smtplib, ssl
import certifi

def send_email(message):
    host = "smtp.gmail.com"
    port = 465

    username = "sinahasan123456789@gmail.com"
    password = "zcnmzounmdwiaxjw"

    receiver = "rkbhasan123@gmail.com"
    context = ssl.create_default_context(cafile=certifi.where())

    with smtplib.SMTP_SSL(host, port, context=context) as server:
        server.login(username, password)
        server.sendmail(username, receiver, message)
        

# send_email("Hello, how are you?")

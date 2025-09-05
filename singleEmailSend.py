#import required librabries
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
import os

#configuration
SMTP_SERVER="smtp.gmail.com"
SMTP_PORT=587
SENDER_EMAIL="bonagiripavani2003@gmail.com"
SENDER_PASSKEY="omkm jrnf tlob iuhy"

#create single email function
def single_email_send(to_email:str,subject:str,body:str):
    msg=MIMEMultipart()
    msg['To']= to_email
    msg['Subject']=subject
    msg['From']=SENDER_EMAIL
    msg.attach(MIMEText(body,'plain'))

#start server
    server=smtplib.SMTP(SMTP_SERVER,SMTP_PORT)
    server.starttls()
    server.login(SENDER_EMAIL, SENDER_PASSKEY)
    server.sendmail(SENDER_EMAIL, to_email ,msg.as_string())
    server.quit()
    print("f successfully to {to_email}")    
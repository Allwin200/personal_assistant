import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import imaplib
import email
import os
from dotenv import load_dotenv

load_dotenv()

class EmailManager:
    def __init__(self):
        self.email = os.getenv('EMAIL')
        self.password = os.getenv('EMAIL_PASSWORD')
        self.smtp_server = "smtp.gmail.com"
        self.smtp_port = 587
        self.imap_server = "imap.gmail.com"
    
    def send_email(self, recipient, subject, body):
        """Send an email"""
        try:
            # Create message
            msg = MIMEMultipart()
            msg['From'] = self.email
            msg['To'] = recipient
            msg['Subject'] = subject
            
            # Attach body
            msg.attach(MIMEText(body, 'plain'))
            
            # Send email
            server = smtplib.SMTP(self.smtp_server, self.smtp_port)
            server.starttls()
            server.login(self.email, self.password)
            server.send_message(msg)
            server.quit()
            
            return f"Email sent to {recipient}"
        
        except Exception as e:
            return f"Failed to send email: {str(e)}"
    
    def read_emails(self, limit=5):
        """Read recent emails"""
        try:
            # Connect to IMAP server
            mail = imaplib.IMAP4_SSL(self.imap_server)
            mail.login(self.email, self.password)
            mail.select('inbox')
            
            # Search for emails
            status, messages = mail.search(None, 'ALL')
            email_ids = messages[0].split()
            
            # Get latest emails
            latest_ids = email_ids[-limit:]
            
            emails = []
            for e_id in latest_ids:
                status, msg_data = mail.fetch(e_id, '(RFC822)')
                msg = email.message_from_bytes(msg_data[0][1])
                
                subject = msg['subject']
                sender = msg['from']
                date = msg['date']
                
                # Get body
                body = ""
                if msg.is_multipart():
                    for part in msg.walk():
                        if part.get_content_type() == "text/plain":
                            body = part.get_payload(decode=True).decode()
                            break
                else:
                    body = msg.get_payload(decode=True).decode()
                
                emails.append({
                    'sender': sender,
                    'subject': subject,
                    'date': date,
                    'body': body[:100] + '...'  # Truncate
                })
            
            mail.close()
            mail.logout()
            
            return emails
        
        except Exception as e:
            return f"Failed to read emails: {str(e)}"

# Global instance
email_manager = EmailManager()

def send_email(command):
    """Parse email command and send"""
    # Example: "send email to john@gmail.com subject hello body how are you"
    parts = command.split()
    try:
        to_index = parts.index('to') + 1
        subject_index = parts.index('subject') + 1
        body_index = parts.index('body') + 1
        
        recipient = parts[to_index]
        subject = ' '.join(parts[subject_index:body_index-1])
        body = ' '.join(parts[body_index:])
        
        return email_manager.send_email(recipient, subject, body)
    
    except:
        return "Please specify: to [email] subject [subject] body [message]"

def read_emails():
    """Read recent emails"""
    emails = email_manager.read_emails(5)
    if isinstance(emails, list):
        if not emails:
            return "No recent emails"
        
        result = "Your recent emails: "
        for i, email_data in enumerate(emails, 1):
            result += f"{i}. From {email_data['sender']}, Subject: {email_data['subject']}. "
        return result
    else:
        return emails
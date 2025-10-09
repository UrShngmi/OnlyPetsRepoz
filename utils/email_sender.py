"""
Email Sender Utility for OnlyPets
Sends notification emails to users
"""
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime

class EmailSender:
    """Email sender for notifications"""
    
    # Email configuration (update these with your SMTP settings)
    SMTP_SERVER = "smtp.gmail.com"  # Change to your SMTP server
    SMTP_PORT = 587
    SENDER_EMAIL = "onlypets.notifications@gmail.com"  # Change to your email
    SENDER_PASSWORD = ""  # Set your email password or app password
    
    @staticmethod
    def send_adoption_approval(recipient_email: str, recipient_name: str, pet_name: str, 
                               visit_date: str, visit_time: str, admin_notes: str = ""):
        """Send adoption approval email with visit schedule"""
        subject = f"🎉 Your Adoption Request for {pet_name} has been Approved!"
        
        body = f"""
        <html>
        <body style="font-family: Arial, sans-serif; line-height: 1.6; color: #333;">
            <div style="max-width: 600px; margin: 0 auto; padding: 20px; background-color: #f9f9f9;">
                <h2 style="color: #4CAF50;">Adoption Request Approved!</h2>
                
                <p>Dear {recipient_name},</p>
                
                <p>Great news! Your adoption request for <strong>{pet_name}</strong> has been approved!</p>
                
                <div style="background-color: #fff; padding: 15px; border-left: 4px solid #4CAF50; margin: 20px 0;">
                    <h3 style="margin-top: 0; color: #4CAF50;">Visit Schedule</h3>
                    <p><strong>Date:</strong> {visit_date}</p>
                    <p><strong>Time:</strong> {visit_time}</p>
                </div>
                
                {f'<div style="background-color: #fff3cd; padding: 15px; border-left: 4px solid #ffc107; margin: 20px 0;"><p><strong>Admin Notes:</strong><br>{admin_notes}</p></div>' if admin_notes else ''}
                
                <p>Please arrive on time for your scheduled visit. During the visit, you will:</p>
                <ul>
                    <li>Meet {pet_name} in person</li>
                    <li>Learn about their care requirements</li>
                    <li>Complete the adoption paperwork</li>
                    <li>Ask any questions you may have</li>
                </ul>
                
                <p>If you need to reschedule or have any questions, please contact us immediately.</p>
                
                <p>We're excited to help you find your new companion!</p>
                
                <p style="margin-top: 30px;">
                    Best regards,<br>
                    <strong>OnlyPets Team</strong>
                </p>
            </div>
        </body>
        </html>
        """
        
        return EmailSender._send_email(recipient_email, subject, body)
    
    @staticmethod
    def send_adoption_rejection(recipient_email: str, recipient_name: str, pet_name: str, reason: str = ""):
        """Send adoption rejection email"""
        subject = f"Update on Your Adoption Request for {pet_name}"
        
        body = f"""
        <html>
        <body style="font-family: Arial, sans-serif; line-height: 1.6; color: #333;">
            <div style="max-width: 600px; margin: 0 auto; padding: 20px; background-color: #f9f9f9;">
                <h2 style="color: #f44336;">Adoption Request Update</h2>
                
                <p>Dear {recipient_name},</p>
                
                <p>Thank you for your interest in adopting <strong>{pet_name}</strong>.</p>
                
                <p>After careful consideration, we regret to inform you that we are unable to approve your adoption request at this time.</p>
                
                {f'<div style="background-color: #fff; padding: 15px; border-left: 4px solid #f44336; margin: 20px 0;"><p><strong>Reason:</strong><br>{reason}</p></div>' if reason else ''}
                
                <p>We encourage you to:</p>
                <ul>
                    <li>Browse other available pets on our platform</li>
                    <li>Contact us if you have any questions</li>
                    <li>Reapply in the future if circumstances change</li>
                </ul>
                
                <p>Thank you for your understanding and continued interest in pet adoption.</p>
                
                <p style="margin-top: 30px;">
                    Best regards,<br>
                    <strong>OnlyPets Team</strong>
                </p>
            </div>
        </body>
        </html>
        """
        
        return EmailSender._send_email(recipient_email, subject, body)
    
    @staticmethod
    def send_booking_confirmation(recipient_email: str, recipient_name: str, service_name: str,
                                  booking_date: str, time_slot: str, pet_name: str = ""):
        """Send service booking confirmation email"""
        subject = f"✅ Booking Confirmed: {service_name}"
        
        time_display = "Morning (9:00 AM - 12:00 PM)" if time_slot == "morning" else "Afternoon (1:00 PM - 5:00 PM)"
        
        body = f"""
        <html>
        <body style="font-family: Arial, sans-serif; line-height: 1.6; color: #333;">
            <div style="max-width: 600px; margin: 0 auto; padding: 20px; background-color: #f9f9f9;">
                <h2 style="color: #2196F3;">Booking Confirmed!</h2>
                
                <p>Dear {recipient_name},</p>
                
                <p>Your service booking has been confirmed!</p>
                
                <div style="background-color: #fff; padding: 15px; border-left: 4px solid #2196F3; margin: 20px 0;">
                    <h3 style="margin-top: 0; color: #2196F3;">Booking Details</h3>
                    <p><strong>Service:</strong> {service_name}</p>
                    <p><strong>Date:</strong> {booking_date}</p>
                    <p><strong>Time:</strong> {time_display}</p>
                    {f'<p><strong>Pet:</strong> {pet_name}</p>' if pet_name else ''}
                </div>
                
                <p><strong>What to bring:</strong></p>
                <ul>
                    <li>Your pet's vaccination records</li>
                    <li>Any special instructions or medications</li>
                    <li>Your booking confirmation</li>
                </ul>
                
                <p>If you need to cancel or reschedule, please contact us at least 24 hours in advance.</p>
                
                <p>We look forward to seeing you!</p>
                
                <p style="margin-top: 30px;">
                    Best regards,<br>
                    <strong>OnlyPets Team</strong>
                </p>
            </div>
        </body>
        </html>
        """
        
        return EmailSender._send_email(recipient_email, subject, body)
    
    @staticmethod
    def _send_email(recipient_email: str, subject: str, html_body: str) -> bool:
        """Internal method to send email"""
        # If no SMTP password is set, simulate sending (for development)
        if not EmailSender.SENDER_PASSWORD:
            print(f"\n{'='*60}")
            print("EMAIL SIMULATION (No SMTP configured)")
            print(f"{'='*60}")
            print(f"To: {recipient_email}")
            print(f"Subject: {subject}")
            print(f"{'='*60}\n")
            return True  # Simulate success
        
        try:
            # Create message
            message = MIMEMultipart("alternative")
            message["From"] = EmailSender.SENDER_EMAIL
            message["To"] = recipient_email
            message["Subject"] = subject
            
            # Attach HTML body
            html_part = MIMEText(html_body, "html")
            message.attach(html_part)
            
            # Send email
            with smtplib.SMTP(EmailSender.SMTP_SERVER, EmailSender.SMTP_PORT) as server:
                server.starttls()
                server.login(EmailSender.SENDER_EMAIL, EmailSender.SENDER_PASSWORD)
                server.send_message(message)
            
            print(f"Email sent successfully to {recipient_email}")
            return True
            
        except Exception as e:
            print(f"Error sending email to {recipient_email}: {e}")
            return False

# Global email sender instance
email_sender = EmailSender()

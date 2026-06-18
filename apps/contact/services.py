from django.core.mail import send_mail
from django.conf import settings
from django.template.loader import render_to_string


class ContactEmailService:
    """Handle all contact form email operations"""
    
    @staticmethod
    def send_admin_notification(contact_data):
        """Send notification email to admin when someone submits contact form"""
        
        subject = f'🔔 New Contact: {contact_data.get("name")} - {contact_data.get("service", "N/A")}'
        
        # Plain text version
        plain_message = f"""
NEW CONTACT FORM SUBMISSION
============================
Name: {contact_data.get('name')}
Email: {contact_data.get('email')}
Phone: {contact_data.get('phone', 'N/A')}
Company: {contact_data.get('company', 'N/A')}
Service: {contact_data.get('service', 'N/A')}
Budget: {contact_data.get('budget', 'N/A')}

Message:
{contact_data.get('message')}

---
Reply to: {contact_data.get('email')}
"""
        
        # HTML version
        html_message = f"""
        <div style="font-family: 'DM Sans', Arial, sans-serif; max-width: 600px; margin: 0 auto; background: #f8fafc; border-radius: 16px; overflow: hidden; box-shadow: 0 4px 20px rgba(0,0,0,0.08);">
            <!-- Header -->
            <div style="background: linear-gradient(135deg, #5b4df5, #8b5cf6, #3b82f6); padding: 28px 30px; text-align: center;">
                <h2 style="color: white; margin: 0; font-family: 'Bricolage Grotesque', sans-serif; font-size: 1.4rem;">🔔 New Contact Form Submission</h2>
                <p style="color: rgba(255,255,255,0.8); margin: 6px 0 0; font-size: 0.85rem;">From R&U Technologys Website</p>
            </div>
            
            <!-- Body -->
            <div style="padding: 30px;">
                <!-- Contact Info -->
                <h3 style="color: #0d0b2a; font-size: 1rem; border-bottom: 2px solid #5b4df5; padding-bottom: 8px; margin-bottom: 16px;">👤 Contact Details</h3>
                <table style="width: 100%; border-collapse: collapse; margin-bottom: 20px;">
                    <tr>
                        <td style="padding: 8px 12px; color: #5b5a7b; font-weight: 600; width: 100px;">Name:</td>
                        <td style="padding: 8px 12px; color: #0d0b2a; font-weight: 500;">{contact_data.get('name')}</td>
                    </tr>
                    <tr style="background: #f0f0ff;">
                        <td style="padding: 8px 12px; color: #5b5a7b; font-weight: 600;">Email:</td>
                        <td style="padding: 8px 12px; color: #0d0b2a; font-weight: 500;">{contact_data.get('email')}</td>
                    </tr>
                    <tr>
                        <td style="padding: 8px 12px; color: #5b5a7b; font-weight: 600;">Phone:</td>
                        <td style="padding: 8px 12px; color: #0d0b2a; font-weight: 500;">{contact_data.get('phone', 'N/A')}</td>
                    </tr>
                    <tr style="background: #f0f0ff;">
                        <td style="padding: 8px 12px; color: #5b5a7b; font-weight: 600;">Company:</td>
                        <td style="padding: 8px 12px; color: #0d0b2a; font-weight: 500;">{contact_data.get('company', 'N/A')}</td>
                    </tr>
                </table>
                
                <!-- Project Details -->
                <h3 style="color: #0d0b2a; font-size: 1rem; border-bottom: 2px solid #5b4df5; padding-bottom: 8px; margin-bottom: 16px;">📋 Project Details</h3>
                <table style="width: 100%; border-collapse: collapse; margin-bottom: 20px;">
                    <tr>
                        <td style="padding: 8px 12px; color: #5b5a7b; font-weight: 600; width: 100px;">Service:</td>
                        <td style="padding: 8px 12px; color: #0d0b2a; font-weight: 500;">{contact_data.get('service', 'N/A')}</td>
                    </tr>
                    <tr style="background: #f0f0ff;">
                        <td style="padding: 8px 12px; color: #5b5a7b; font-weight: 600;">Budget:</td>
                        <td style="padding: 8px 12px; color: #0d0b2a; font-weight: 500;">{contact_data.get('budget', 'N/A')}</td>
                    </tr>
                </table>
                
                <!-- Message -->
                <h3 style="color: #0d0b2a; font-size: 1rem; border-bottom: 2px solid #5b4df5; padding-bottom: 8px; margin-bottom: 16px;">💬 Message</h3>
                <div style="background: #f0f0ff; padding: 16px; border-radius: 10px; line-height: 1.7; color: #0d0b2a; margin-bottom: 20px;">
                    {contact_data.get('message')}
                </div>
                
                <!-- Reply Info -->
                <div style="padding: 14px; background: linear-gradient(135deg, #ede9fe, #ddd6fe); border-radius: 10px; text-align: center;">
                    <p style="margin: 0; color: #5b4df5; font-weight: 600;">📧 Reply to: <a href="mailto:{contact_data.get('email')}" style="color: #5b4df5;">{contact_data.get('email')}</a></p>
                </div>
            </div>
            
            <!-- Footer -->
            <div style="background: #0d0b2a; padding: 16px; text-align: center;">
                <p style="color: rgba(255,255,255,0.5); margin: 0; font-size: 0.75rem;">R&U Technologys — Premium Software Development Agency</p>
            </div>
        </div>
        """
        
        try:
            send_mail(
                subject=subject,
                message=plain_message,
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[settings.CONTACT_EMAIL],
                fail_silently=False,
                html_message=html_message,
            )
            return True
        except Exception as e:
            print(f"❌ Email Error: {e}")
            return False
    
    @staticmethod
    def send_auto_reply(contact_data):
        """Send auto-reply confirmation to the person who submitted the form"""
        
        name = contact_data.get('name', 'there')
        email = contact_data.get('email')
        
        subject = f'✅ Thank you for contacting R&U Technologys, {name}!'
        
        plain_message = f"""
Hi {name},

Thank you for reaching out to R&U Technologys!

We've received your message and our team will review it within 24 hours.

Here's what you submitted:
- Service: {contact_data.get('service', 'N/A')}
- Message: {contact_data.get('message', '')[:100]}...

In the meantime:
• Browse our services: https://rutechnologies.com/services/
• Check our FAQ: https://rutechnologies.com/faq/
• View our work: https://rutechnologies.com/portfolio/

Best regards,
R&U Technologys Team
rutechnologies27@gmail.com
"""
        
        html_message = f"""
        <div style="font-family: 'DM Sans', Arial, sans-serif; max-width: 550px; margin: 0 auto; background: #f8fafc; border-radius: 16px; overflow: hidden; box-shadow: 0 4px 20px rgba(0,0,0,0.08);">
            <div style="background: linear-gradient(135deg, #10b981, #059669); padding: 28px 30px; text-align: center;">
                <div style="font-size: 3rem; margin-bottom: 8px;">✅</div>
                <h2 style="color: white; margin: 0; font-family: 'Bricolage Grotesque', sans-serif;">Message Received!</h2>
            </div>
            <div style="padding: 28px;">
                <p style="color: #0d0b2a; font-size: 1rem; line-height: 1.7;">Hi <strong>{name}</strong>,</p>
                <p style="color: #5b5a7b; line-height: 1.7;">Thank you for reaching out to R&U Technologys! We've received your message and our team will review it within <strong style="color: #5b4df5;">24 hours</strong>.</p>
                
                <div style="background: #f0f0ff; padding: 16px; border-radius: 10px; margin: 20px 0;">
                    <p style="margin: 0 0 8px; color: #5b5a7b;"><strong>Service:</strong> {contact_data.get('service', 'N/A')}</p>
                    <p style="margin: 0; color: #5b5a7b;"><strong>Message:</strong> {contact_data.get('message', '')[:100]}...</p>
                </div>
                
                <p style="color: #5b5a7b; line-height: 1.7; margin-bottom: 20px;">In the meantime, feel free to explore:</p>
                <div style="margin-bottom: 20px;">
                    <a href="https://rutechnologies.com/services/" style="display: inline-block; padding: 10px 20px; background: #5b4df5; color: white; text-decoration: none; border-radius: 20px; font-size: 0.85rem; margin: 4px;">Our Services</a>
                    <a href="https://rutechnologies.com/faq/" style="display: inline-block; padding: 10px 20px; background: #f0f0ff; color: #5b4df5; text-decoration: none; border-radius: 20px; font-size: 0.85rem; margin: 4px;">FAQ</a>
                </div>
                
                <p style="color: #5b5a7b;">Best regards,<br><strong>R&U Technologys Team</strong><br><a href="mailto:rutechnologies27@gmail.com" style="color: #5b4df5;">rutechnologies27@gmail.com</a></p>
            </div>
        </div>
        """
        
        try:
            send_mail(
                subject=subject,
                message=plain_message,
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[email],
                fail_silently=True,  # Don't crash if auto-reply fails
                html_message=html_message,
            )
            return True
        except Exception as e:
            print(f"❌ Auto-reply Error: {e}")
            return False
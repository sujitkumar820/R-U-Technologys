from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import ContactForm
from .services import ContactEmailService


def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        
        if form.is_valid():
            # Save to database (if model exists)
            try:
                contact = form.save()
            except:
                contact = None
            
            # Prepare data for email
            contact_data = {
                'name': form.cleaned_data.get('name'),
                'email': form.cleaned_data.get('email'),
                'phone': form.cleaned_data.get('phone', 'N/A'),
                'company': form.cleaned_data.get('company', 'N/A'),
                'service': form.cleaned_data.get('service', 'N/A'),
                'budget': form.cleaned_data.get('budget', 'N/A'),
                'message': form.cleaned_data.get('message'),
            }
            
            # Send notification to admin
            email_sent = ContactEmailService.send_admin_notification(contact_data)
            
            # Send auto-reply to user
            ContactEmailService.send_auto_reply(contact_data)
            
            if email_sent:
                messages.success(request, '✅ Message sent successfully! We\'ll get back to you within 24 hours.')
            else:
                messages.success(request, '✅ Message received! We\'ll get back to you soon.')
            
            return redirect('/contact/')
        else:
            messages.error(request, '❌ Please fix the errors below and try again.')
    else:
        form = ContactForm()
    
    return render(request, 'contact/contact.html', {'form': form})
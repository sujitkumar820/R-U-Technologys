from django import forms


SERVICE_CHOICES = [
    ('', 'Select a service...'),
    ('web', 'Web Development'),
    ('mobile', 'Mobile App Development'),
    ('ui-ux', 'UI/UX Design'),
    ('ecommerce', 'E-commerce Development'),
    ('ai', 'AI Solutions'),
    ('cloud', 'Cloud & DevOps'),
    ('digital-marketing', 'Digital Marketing'),
    ('seo', 'SEO Services'),
    ('other', 'Other'),
]

BUDGET_CHOICES = [
    ('', 'Select budget range...'),
    ('1k-5k', '₹83,000 - ₹4,15,000'),
    ('5k-15k', '₹4,15,000 - ₹12,45,000'),
    ('15k-50k', '₹12,45,000 - ₹41,50,000'),
    ('50k+', '₹41,50,000+'),
    ('not-sure', 'Not Sure Yet'),
]


class ContactForm(forms.Form):
    """Contact form without model dependency"""
    name = forms.CharField(
        max_length=200,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'John Doe',
        })
    )
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'john@company.com',
        })
    )
    phone = forms.CharField(
        max_length=30,
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': '+91 95656 71751',
        })
    )
    company = forms.CharField(
        max_length=200,
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Your Company',
        })
    )
    service = forms.ChoiceField(
        choices=SERVICE_CHOICES,
        required=True,
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    budget = forms.ChoiceField(
        choices=BUDGET_CHOICES,
        required=False,
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    message = forms.CharField(
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'rows': 5,
            'placeholder': 'Describe your project, goals, timeline, and any specific requirements...',
        })
    )
    
    def clean_name(self):
        name = self.cleaned_data.get('name')
        if len(name) < 2:
            raise forms.ValidationError('Name must be at least 2 characters.')
        return name




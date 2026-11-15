from django import forms
from .models import PublicEnquiry
class PublicEnquiryForm(forms.ModelForm):
    class Meta:
        model=PublicEnquiry
        fields=['name','organisation','email','phone','service_line','message','consent']
        widgets={'message':forms.Textarea(attrs={'rows':5}), 'consent':forms.CheckboxInput()}
    def clean_consent(self):
        value=self.cleaned_data.get('consent')
        if not value: raise forms.ValidationError('Please confirm that you have read the privacy notice before submitting.')
        return value

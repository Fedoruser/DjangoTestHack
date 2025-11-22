from django import forms
from .models import Orders

class OrdersForm(forms.ModelForm):
    class Meta:
        model = Orders
        fields = ['course','date','payment']
        widgets = {
            'date' : forms.DateInput(attrs={'type':'date'})
        }
        
        
        
class ReviewForm(forms.ModelForm):
    class Meta:
        model = Orders
        fields = ['review_text']
       
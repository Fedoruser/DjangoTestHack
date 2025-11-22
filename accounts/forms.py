# Форма регистрации

from django.contrib.auth.forms import UserCreationForm
from accounts.models import CustomUser


class CustomUserCreatioForm(UserCreationForm):
    class Meta():
        model = CustomUser
        fields = ('username','email','full_name','phone','password1','password2')
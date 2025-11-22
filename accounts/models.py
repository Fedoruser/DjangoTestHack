# Модель базы данных авторизации
from django.db import models
from django.contrib.auth.models import AbstractUser
from django_cryptography.fields import encrypt
from phonenumber_field.modelfields import PhoneNumberField
from django.core.validators import RegexValidator

class CustomUser(AbstractUser):
    
    login_validator = RegexValidator(
        regex=r'^[a-zA-Z0-9]{6,}$',
        message='(латиница и цифры, не менее 6 символов)'
    )
    
    full_name_validator = RegexValidator(
        regex=r'^[а-яА-ЯёЁ\s]+$',
        message='(символы кириллицы и пробелы)'
    )
    
    username = models.CharField(
        unique=True,
        max_length=120,
        verbose_name='Логин',
        )
    
    
    email = models.EmailField(
        unique=True,
        max_length=120, 
        verbose_name='Почта'
    )
    
    full_name = encrypt(models.CharField(
        max_length=120,
        verbose_name='ФИО',
        validators=[full_name_validator]
    ))
    
    phone = encrypt(PhoneNumberField(region='RU'))
 
    
    class Meta:
        verbose_name = 'Пользователь'
        verbose_name_plural = 'Пользователи'
    
    def __str__(self):
        return f"{self.username} - {self.full_name}"
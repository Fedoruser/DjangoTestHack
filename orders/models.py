
# модель базы данных курсов

from django.db import models
from django.conf import settings
class Orders(models.Model):
    
    COURE = [
        ('base_algoritm_programming','Основы алгоритмизации и программирования'),
        ('base_disign','Основы веб-дизайна,'),
        ('base_db','Основы проектирования баз данных,'),
        
    ]
    
    PAYMENT = [
        ('cash','наличные'),
        ('pay_on_number','по номеру телефона'),
    ]
    
    STATUS = [
        ('new','новая'),
        ('in_progress','Идет обучение'),
        ('completed','Обучение завершено'),
        
    ]
    
    user = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE)
    
    course = models.CharField(max_length=120,choices=COURE,verbose_name='выберите курс')
    
    date = models.DateField('Дата')
    
    payment = models.CharField(max_length=120,choices=PAYMENT,verbose_name='способ оплаты')
    
    status = models.CharField(max_length=120,choices=STATUS,default='new')
    
    review_text = models.TextField('Отзыв',blank=True)
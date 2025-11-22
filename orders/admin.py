from django.contrib import admin
from .models import Orders

@admin.register(Orders)
class OrdersAdmin(admin.ModelAdmin):
    list_display = ('user', 'course', 'date', 'payment', 'status')
    list_filter = ('status', 'payment', 'course')
    search_fields = ('user__username', 'course')

# urls курсов 

from django.urls import path
from .views import add_review, create_order_view,all_order_view
urlpatterns = [
    path('my_course/',all_order_view,name='my_course'),
    path('create_course/',create_order_view,name='create_course'),
    path('orders/<int:order_id>/review/', add_review, name='add_review'),
]

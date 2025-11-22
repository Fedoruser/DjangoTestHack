# urls авторизаци

from django.urls import path
from .views import home_view, registration_vew, login_view,accept_cookies
from django.contrib.auth.views import LogoutView

urlpatterns = [
    path('', home_view, name='home'),
    path('registration/', registration_vew, name='registration'),
    path('login/', login_view, name='login'),
    path('logout/', LogoutView.as_view(next_page='home'), name='logout'),
    path('accept-cookies/', accept_cookies, name='accept_cookies'),

]

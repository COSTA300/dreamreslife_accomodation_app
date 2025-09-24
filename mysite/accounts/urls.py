from django.urls import path
from . import views

app_name = 'accounts'

urlpatterns = [
    path('login/', views.login_view, name='login_page'),
    path('signup/', views.signup_view, name='signup_page'),
    path('signout/', views.signout_view, name='signout_page'),
    path('profile/', views.profile_view, name='profile_page'),
]

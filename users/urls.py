from django.urls import path
from . import views

app_name = 'users'

urlpatterns = [
    
    path('', views.profile_view, name='profile'),       # User profile page
    path('signup/', views.signup_view, name='signup'),  # Signup page
]

from django.shortcuts import render
from .models import Profile

def profile_list(request):
    profiles = Profile.objects.select_related('user').all()
    return render(request, 'users/profile_list.html', {'profiles': profiles})
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm

@login_required
def profile_view(request):
    return render(request, 'users/profile.html')

def signup_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('users:profile')
    else:
        form = UserCreationForm()
    return render(request, 'users/signup.html', {'form': form})


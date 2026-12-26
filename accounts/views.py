from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.forms import AuthenticationForm
from django.views.decorators.http import require_POST

from .forms import RegistrationForm
from .models import User 

# Create your views here.

def register_view(request):

    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method =='POST':
        form = RegistrationForm(request.POST)

        if form.is_valid():
            user = form.save()
            messages.success(request,'Registration successful! Please log in.')
            return redirect('login')

    else:
        form = RegistrationForm()

    return render(
        request,'accounts/register.html',
        {'form':form}

    )

def login_view(request):

    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        form = AuthenticationForm(request,data=request.POST)
        
        if form.is_valid():
            user= form.get_user()
            login(request,user)
            return redirect('dashboard')

    else:
        form = AuthenticationForm()


    return render(request,'accounts/login.html',
                  {'form':form}
                 )

@require_POST
@login_required
def logout_view(request):
    logout(request)
    return redirect('login')

@login_required
def dashboard_view(request):

    user = request.user

    if user.role == user.Role.INSTRUCTOR:
        if user.instructor_approved:
            return render(request,'dashboards/instructor.html')

        return render(request,'dashboards/pending_approval.html')


    return render(request,'dashboards/student.html')

            

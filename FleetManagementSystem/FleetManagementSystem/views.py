from django.http import HttpResponse
from FleetManagementSystem.FleetManagementSystem.utils import render_auto
from django.shortcuts import redirect
from django.contrib.auth import login
from django.contrib.auth.models import Group
from django.contrib.auth.views import LoginView
from .forms import CustomLoginForm, CustomRegisterForm
import sys
import os


def index(request):
    return render_auto(request)


def register(request):
    if request.method == 'POST':
        form = CustomRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            normalUserGroup = Group.objects.get(name="Normal User")
            normalUserGroup.user_set.add(user)  # Adding user to normal user group
            login(request, user)
            return redirect('index')
    else:
        form = CustomRegisterForm()
    return render_auto(request, 'registration/register.html', {'form': form})


def logged_out(request):
    return render_auto(request,"registration/logout.html")


def sitemap(request):
    return render_auto(request)


class CustomLoginView(LoginView):
    authentication_form = CustomLoginForm
    template_name = 'registration/login.html'



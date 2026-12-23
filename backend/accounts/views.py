from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.shortcuts import redirect, render

from .forms import LoginForm, RegistrationForm


def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')

    form = LoginForm(request, data=request.POST or None)
    if request.method == 'POST' and form.is_valid():
        login(request, form.get_user())
        return redirect('dashboard')
    return render(request, 'accounts/auth/login.html', {'form': form})


def register_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')

    form = RegistrationForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Tu cuenta fue creada. Ya puedes iniciar sesión.')
        return redirect('login')
    return render(request, 'accounts/auth/register.html', {'form': form})


@login_required
def dashboard_view(request):
    return render(request, 'accounts/dashboard/index.html')


@login_required
def users_view(request):
    users = User.objects.all().order_by('date_joined')
    return render(request, 'accounts/users/list.html', {'users': users})


@login_required
def product_entry_view(request):
    if request.method == 'POST':
        messages.warning(
            request,
            'El registro de artículos todavía no está habilitado porque falta definir su almacenamiento.',
        )
        return redirect('product_entry')
    return render(request, 'accounts/products/entry.html')


@login_required
def logout_view(request):
    logout(request)
    messages.success(request, 'Has cerrado sesión correctamente.')
    return redirect('login')

from django.shortcuts import redirect, render

from .models import LoginForm, User, UserRegistrationForm


def register(request):
    if request.method == "POST":
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("login")
    else:
        form = UserRegistrationForm()
    return render(request, "register.html", {"form": form})


def login_view(request):
    if request.method == "GET":
        request.session.pop("user_id", None)

    if request.method == "POST":
        form = LoginForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data["email"]
            password = form.cleaned_data["password"]
            user = User.objects.filter(email=email, password=password).first()
            if user:
                request.session["user_id"] = user.id
                return redirect("dashboard")
            form.add_error(None, "Email ou senha inválidos.")
    else:
        form = LoginForm()
    return render(request, "login.html", {"form": form})


def dashboard(request):
    user_id = request.session.get("user_id")
    user = User.objects.filter(id=user_id).first() if user_id else None
    if not user:
        return redirect("login")
    return render(request, "dashboard.html", {"user": user})

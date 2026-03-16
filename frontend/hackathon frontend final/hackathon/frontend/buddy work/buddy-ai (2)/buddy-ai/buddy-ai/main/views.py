from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages


def home(request):
    return render(request, "main/index.html")


@login_required
def ai_page_view(request):
    return render(request, "main/ai_page.html")


def about_view(request):
    return render(request, "main/about.html")


def signup_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")

        if User.objects.filter(username=username).exists():
            return render(request, "main/signup.html", {
                "error": "Username already exists"
            })

        User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        messages.success(request, "Account created successfully. You can now login.")
        return redirect("login")

    return render(request, "main/signup.html")


@login_required
def admin_signup_view(request):
    if not request.user.is_superuser:
        messages.error(request, "Only admin can create admin accounts.")
        return redirect("login")

    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")

        if User.objects.filter(username=username).exists():
            return render(request, "main/admin_signup.html", {
                "error": "Username already exists"
            })

        User.objects.create_superuser(
            username=username,
            email=email,
            password=password
        )

        messages.success(request, "Admin account created successfully.")
        return redirect("login")

    return render(request, "main/admin_signup.html")


def login_view(request):
    if request.GET.get("next"):
        messages.info(request, "Please login to access the dashboard.")

    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            if user.is_superuser:
                return redirect("dashboard")
            return redirect("ai_page")
        else:
            messages.error(request, "Invalid username or password")

    return render(request, "main/login.html")


@login_required
def dashboard_view(request):
    first_letter = request.user.username[:1].upper()
    if request.user.is_superuser:
        user_data = User.objects.all().values("id", "username", "email", "date_joined")
        return render(request, "main/dashboard.html", {
            "user_data": user_data,
            "first_letter": first_letter,
        })

    # user dashboard
    return render(request, "main/user_dashboard.html", {
        "first_letter": first_letter,
        "user": request.user,
    })

@login_required
def profile_view(request):
    return render(request, "main/profile.html", {
        "first_letter": request.user.username[:1].upper(),
    })

@login_required
def edit_profile_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        request.user.username = username
        request.user.email = email
        request.user.save()
        messages.success(request, "Profile updated successfully.")
        return redirect("dashboard")

    return render(request, "main/edit_profile.html", {
        "first_letter": request.user.username[:1].upper(),
    })

@login_required
def download_users_csv(request):
    import csv
    from django.http import HttpResponse

    users = User.objects.all().values("id", "username", "email", "date_joined")
    response = HttpResponse(content_type="text/csv")
    response["Content-Disposition"] = "attachment; filename=users.csv"

    writer = csv.writer(response)
    writer.writerow(["id", "username", "email", "date_joined"])
    for u in users:
        writer.writerow([u["id"], u["username"], u["email"], u["date_joined"]])

    return response


def logout_view(request):
    logout(request)
    return redirect("home")
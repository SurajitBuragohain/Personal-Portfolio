from django.contrib import messages
from django.shortcuts import redirect, render

from .forms import ContactMessageForm


PROFILE = {
    "name": "Surajit Buragohain",
    "role": "Full-Stack Django Developer",
    "location": "India",
    "email": "surajitburagohain43@gmail.com",
    "github": "https://github.com/SurajitBuragohain",
    "linkedin": "https://www.linkedin.com/in/surajit-buragohain-2004s/",
}

PROJECTS = [
    {
        "title": "Jeeva Bindhu",
        "description": "An Android application built with Kotlin, Firebase Authentication, Firestore, XML UI, Material Design, Gradle, emulator and real-device testing, GitHub version control, and generative AI support for development and debugging.",
        "stack": "Android Studio, Kotlin, Firebase, XML, Material Design",
        "github": "https://github.com/SurajitBuragohain/Jeeva_Bindhu",
        "live": "https://github.com/SurajitBuragohain/Jeeva_Bindhu/releases/tag/v1.0",
    },
    {
        "title": "Snake Game",
        "description": "A browser-based classic snake game with keyboard controls, score tracking, and responsive gameplay.",
        "stack": "JavaScript, HTML, CSS",
        "github": "https://github.com/SurajitBuragohain",
        "live": "https://github.com/SurajitBuragohain",
    },
    {
        "title": "Tic-Tac-Toe Game",
        "description": "A clean two-player tic-tac-toe game with win detection, draw handling, and simple browser UI.",
        "stack": "JavaScript, HTML, CSS",
        "github": "https://github.com/SurajitBuragohain",
        "live": "https://github.com/SurajitBuragohain",
    },
    {
        "title": "Resume Builder",
        "description": "A Python project for creating structured resumes from user details with a simple generation workflow.",
        "stack": "Python",
        "github": "https://github.com/SurajitBuragohain",
        "live": "https://github.com/SurajitBuragohain",
    },
]


def home(request):
    return render(request, "portfolio/home.html", {"profile": PROFILE, "projects": PROJECTS[:2]})


def about(request):
    return render(request, "portfolio/about.html", {"profile": PROFILE})


def projects(request):
    return render(request, "portfolio/projects.html", {"projects": PROJECTS})


def contact(request):
    if request.method == "POST":
        form = ContactMessageForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Thanks for reaching out. I will reply soon.")
            return redirect("contact")
    else:
        form = ContactMessageForm()

    return render(request, "portfolio/contact.html", {"form": form, "profile": PROFILE})

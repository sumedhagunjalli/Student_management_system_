from django.shortcuts import render, redirect, get_object_or_404
from .models import Student, Course
from django.db.models import Count
from django.core.paginator import Paginator

from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages


# ---------------- DASHBOARD ---------------- #

@login_required(login_url="login")
def dashboard(request):
    # basic totals
    student_count = Student.objects.count()
    course_count = Course.objects.count()

    # per-course counts for details
    courses = Course.objects.annotate(student_count=Count('student')).order_by('-student_count')
    context = {
        'student_count': student_count,
        'course_count': course_count,
        'top_courses': courses[:6],
    }
    return render(request, 'core/dashboard.html', context)


# ---------------- AUTH ---------------- #

def login_view(request):
    # ✅ IMPORTANT FIX: if already logged in, stay in dashboard
    if request.user.is_authenticated:
        return redirect("dashboard")

    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect("dashboard")
        else:
            messages.error(request, "Invalid username or password")

    return render(request, "core/login.html")


def register_view(request):
    if request.user.is_authenticated:
        return redirect("dashboard")

    if request.method == "POST":
        username = request.POST.get("username")
        first_name = request.POST.get("first_name")
        last_name = request.POST.get("last_name")
        email = request.POST.get("email")
        phone = request.POST.get("phone")
        password = request.POST.get("password")
        confirm = request.POST.get("confirm")

        if password != confirm:
            messages.error(request, "Passwords do not match")
            return redirect("register")

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect("register")

        User.objects.create_user(
            username=username,
            password=password,
            first_name=first_name,
            last_name=last_name,
            email=email
        )

        messages.success(request, "Registration successful. Please login.")
        return redirect("login")

    return render(request, "core/register.html")


def logout_view(request):
    logout(request)
    return redirect("login")


# ---------------- STUDENTS ---------------- #

@login_required(login_url="login")
def student_list(request):
    students = Student.objects.all()
    return render(request, 'core/student_list.html', {'students': students})


@login_required(login_url="login")
def add_student(request):
    courses = Course.objects.all()

    if request.method == 'POST':
        Student.objects.create(
            full_name=request.POST.get("full_name"),
            email=request.POST.get("email"),
            age=request.POST.get("age"),
            course_id=request.POST.get("course")
        )
        return redirect("student_list")

    return render(request, 'core/add_student.html', {"courses": courses})


@login_required(login_url="login")
def edit_student(request, pk):
    student = get_object_or_404(Student, pk=pk)
    courses = Course.objects.all()

    if request.method == 'POST':
        student.full_name = request.POST.get('full_name')
        student.email = request.POST.get('email')
        student.age = request.POST.get('age')
        student.course_id = request.POST.get('course')
        student.save()
        return redirect('student_list')

    return render(request, 'core/edit_student.html', {
        'student': student,
        'courses': courses
    })


@login_required(login_url="login")
def delete_student(request, pk):
    student = get_object_or_404(Student, pk=pk)
    student.delete()
    return redirect("student_list")


# ---------------- COURSES ---------------- #

@login_required(login_url="login")
def course_list(request):
    if request.method == "POST":
        name = request.POST.get("name")
        description = request.POST.get("description", "")
        thumb = request.FILES.get('thumbnail')
        Course.objects.create(
            name=name,
            description=description,
            thumbnail=thumb
        )
        return redirect("course_list")

    # annotate with student counts and paginate
    qs = Course.objects.annotate(student_count=Count('student'))
    paginator = Paginator(qs.order_by('name'), 8)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, "core/course_list.html", {"courses": page_obj.object_list, "page_obj": page_obj})


@login_required(login_url="login")
def edit_course(request, pk):
    course = get_object_or_404(Course, pk=pk)

    if request.method == 'POST':
        course.name = request.POST.get('name')
        course.description = request.POST.get('description', course.description)
        course.save()
        return redirect('course_list')

    return render(request, 'core/edit_course.html', {'course': course})


@login_required(login_url="login")
def delete_course(request, pk):
    Course.objects.filter(pk=pk).delete()
    return redirect("course_list")

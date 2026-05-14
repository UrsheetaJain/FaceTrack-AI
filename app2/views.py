from django.shortcuts import render, redirect, get_object_or_404
from .capture_faces import capture_faces
from .models import Student, Attendance
from datetime import datetime, date


# -------------------------
# LOGIN PAGE
# -------------------------
def login_page(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        if username == "Ursh" and password == "Ursh123":
            request.session["user"] = username
            return redirect("home")
        else:
            return render(
                request,
                "app2/login.html",
                {"error": "Invalid Username or Password"}
            )

    return render(request, "app2/login.html")


# -------------------------
# HOME PAGE
# -------------------------
def home_page(request):
    if not request.session.get("user"):
        return redirect("login")

    return render(request, "app2/home.html")


# -------------------------
# LOGOUT
# -------------------------
def logout_view(request):
    request.session.flush()
    return render(request, "app2/logout.html")


# -------------------------
# STUDENT REGISTRATION
# -------------------------
def register_student(request):
    if not request.session.get("user"):
        return redirect("login")

    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        phone = request.POST.get("phone")
        student_class = request.POST.get("student_class")

        if not name or not email or not phone or not student_class:
            return render(request, "app2/register.html",
                          {"error": "All fields are required"})

        if Student.objects.filter(email=email).exists():
            return render(request, "app2/register.html",
                          {"error": "Email already registered"})

        student = Student.objects.create(
            name=name,
            email=email,
            phone=phone,
            student_class=student_class
        )

        return render(request, "app2/success.html")

    return render(request, "app2/register.html")


# -------------------------
# VIEW STUDENTS
# -------------------------
def students_page(request):
    if not request.session.get("user"):
        return redirect("login")

    students = Student.objects.all()

    return render(
        request,
        "app2/students.html",
        {"students": students}
    )


# -------------------------
# AUTHORIZE STUDENT
# -------------------------
def authorize_student(request, id):
    if not request.session.get("user"):
        return redirect("login")

    student = get_object_or_404(Student, id=id)

    student.authorized = True
    student.save()

    return redirect("students")


# -------------------------
# ATTENDANCE PAGE
# -------------------------
# Camera opens ONLY when user clicks Open Camera button
def attendance_page(request):
    if not request.session.get("user"):
        return redirect("login")

    students = Student.objects.filter(authorized=True)

    return render(
        request,
        "app2/attendance.html",
        {"students": students}
    )


# -------------------------
# MARK ATTENDANCE
# -------------------------
def mark_attendance(request):
    if not request.session.get("user"):
        return redirect("login")

    if request.method == "POST":
        student_id = request.POST.get("student_id")

        if not student_id:
            return redirect("attendance")

        student = get_object_or_404(Student, id=student_id)

        current_date = date.today()
        current_time = datetime.now().time()

        # Check today's record
        existing_record = Attendance.objects.filter(
            student=student,
            date=current_date
        ).first()

        # CHECK OUT
        if existing_record:
            # Only if checkout not already done
            if not existing_record.check_out:
                existing_record.check_out = current_time
                existing_record.save()

        # CHECK IN
        else:
            Attendance.objects.create(
                student=student,
                date=current_date,
                check_in=current_time
            )

        return redirect("records")

    return redirect("attendance")


# -------------------------
# RECORDS PAGE
# -------------------------
def records_page(request):
    if not request.session.get("user"):
        return redirect("login")

    records = Attendance.objects.all().order_by(
        "-date",
        "check_in",
        "check_out",
    )

    return render(
        request,
        "app2/records.html",
        {"records": records}
    )
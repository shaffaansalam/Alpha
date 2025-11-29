from django.shortcuts import render, redirect,get_object_or_404,HttpResponse
from django.contrib import messages
from .forms import BatchForm,StudentForm,TutorForm,TutorRegistrationForm,RegisterForm,AttendanceForm
from .models import Batch,Student,Tutor,UserProfile,Attendance
from django.utils import timezone
from datetime import timedelta, date
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.contrib.auth.models import User
from django.db import transaction
from django import forms
from django.contrib.auth import login
# from .decorators import tutor_required,student_required
from django.contrib.auth.decorators import login_required



def batch_list(request):
    batches = Batch.objects.all().order_by('batch_id')
    return render(request, 'batch_list.html', {'batches': batches})

@login_required(login_url='login') 
def batch_create(request):
    if request.method == 'POST':
        form = BatchForm(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Batch created successfully!")
            return redirect('batch_list')
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        form = BatchForm()
    return render(request, 'batch_create.html', {'form': form})

@login_required(login_url='login') 
def batch_update(request, batch_id):
    batch = get_object_or_404(Batch, pk=batch_id)

    if request.method == 'POST':
        tutor_id = request.POST.get('tutor')
        tutor = Tutor.objects.get(pk=tutor_id)

        batch.name = request.POST.get('name')
        batch.start_date = request.POST.get('start_date')
        batch.end_date = request.POST.get('end_date')
        batch.tutor = tutor

      
        if request.FILES.get('image'):
            batch.image = request.FILES['image']

        batch.save()
        messages.success(request, "Batch updated successfully!")
        return redirect('batch_list')

    tutors = Tutor.objects.all()
    return render(request, 'batch_update.html', {'batch': batch, 'tutors': tutors})



@login_required(login_url='login') 
def batch_delete(request, batch_id):
    batch = get_object_or_404(Batch, pk=batch_id)
    batch.delete()
    messages.success(request, "Batch deleted successfully!")
    return redirect('batch_list')


@login_required(login_url='login') 
def batchsview(request, batch_id):
    batch = get_object_or_404(Batch, pk=batch_id)
    students = Student.objects.filter(batch=batch)
    return render(request, 'batchsview.html', {'batch': batch, 'students': students})



def tutor_list(request):
    tutors = Tutor.objects.all()
    return render(request, "tutor_list.html", {"tutors": tutors})



@login_required(login_url='login') 
def tutor_create(request):
    if request.method == 'POST':
        form = TutorForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Tutor created successfully!")
            return redirect('tutor_list')
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        form = TutorForm()
    return render(request, 'tutor_create.html', {'form': form})

@login_required(login_url='login') 
def tutor_update(request, id):
    tutor = Tutor.objects.get(tutor_id=id)

    if request.method == "POST":
        tutor.name = request.POST.get("name")
        tutor.contact = request.POST.get("contact")
        tutor.email = request.POST.get("email")
        tutor.expertise = request.POST.get("expertise")

        # Important: Handle image update
        if request.FILES.get("image"):
            tutor.image = request.FILES["image"]

        tutor.save()
        return redirect("tutor_list")

    return render(request, "tutor_update.html", {"tutor": tutor})

@login_required(login_url='login') 
def tutor_delete(request, id):
    batch = get_object_or_404(Tutor, tutor_id=id)
    batch.delete()
    messages.success(request, "Tutor deleted successfully!")
    return redirect('tutor_list')

# def tutorsview(request,id):
#     print('--------------------------------------',id)
#     batch = get_object_or_404(Tutor,tutor_id=id)
#     print('-------------------',batch)
#     students = Tutor.objects.filter(batch=batch)
#     return render(request, 'tutorsview.html', {'batch': batch, 'students': students})

def tutorsview(request, id):
    batch = get_object_or_404(Batch, batch_id=id)
    tutors = Tutor.objects.filter(batch=batch)
    return render(request, 'tutorsview.html', {
        'batch': batch,
        'tutors': tutors
    })



@login_required(login_url='login') 
def student_create(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            student = form.save() 
            # user = User.objects.create_user(username=student.name.lower(), password='student123')
            # student.user = user
            # student.save() 
            # messages.success(request, f"Student created with login: {user.username} / student123")
            return redirect('batchsview',student.batch.batch_id) 
    else:
        form = StudentForm()
    return render(request, 'student_create.html', {'form': form})



@login_required(login_url='login') 
def student_update(request, id):
    student = get_object_or_404(Student, id=id)
    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            messages.success(request, "Student updated successfully!")
            return redirect('batchsview', batch_id=student.batch.batch_id)

    else:
        form = StudentForm(instance=student)
    return render(request, 'student_update.html', {'form': form, 'student': student})

@login_required(login_url='login') 
def student_delete(request, id):
    student = get_object_or_404(Student, id=id)
    if request.method == 'POST':
        batch_id = student.batch.batch_id
        student.delete()
        messages.success(request, "Student deleted successfully!")
        return redirect('batchsview', batch_id=student.batch.batch_id)
    return render(request, 'student_delete.html', {'student': student})



@transaction.atomic
@login_required(login_url='login') 
def tutor_register(request):
    if request.method == 'POST':
        form = TutorRegistrationForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            confirm_password = form.cleaned_data['confirm_password']
            name = form.cleaned_data['name']
            contact = form.cleaned_data['contact']
            email = form.cleaned_data['email']

            if User.objects.filter(username=username).exists():
                messages.error(request, "Username already taken.")
                return redirect('tutor_register')

            user = User.objects.create_user(username=username, password=password)
            tutor = Tutor.objects.create(
                user=user,
                name=name,
                contact=contact,
                emil=email
            )

            auth_login(request, user)
            messages.success(request, f"Welcome, {tutor.name}! You are now logged in.")
            return redirect('tutor_dashboard')

        else:
            messages.error(request, "Please correct the errors below.")
    else:
        form = TutorRegistrationForm()

    return render(request, 'tutor_register.html', {'form': form})

def tutor_dashboard(request):
    tutor = Tutor.objects.filter(user=request.user).first()

    if not tutor:
        messages.warning(request, "Tutor profile not found for this user.")
        return redirect('home')

    attendance_records = Attendance.objects.filter(
        student__batch__in=tutor.batches.all()
    ).order_by('-date')

    present_days = attendance_records.filter(status='Present').count()
    absent_days = attendance_records.filter(status='Absent').count()

    context = {
        'tutor': tutor,
        'attendance_records': attendance_records,
        'present_days': present_days,
        'absent_days': absent_days,
    }

    return render(request, "tutor_dashboard.html", context)


def tutor_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)

        if user is not None:
            auth_login(request, user)
            messages.success(request, f"Welcome back, {user.username}!")
            return redirect('tutor_dashboard')
        else:
            messages.error(request, "Invalid username or password.")
    return render(request, 'tutor_login.html')

def tutor_logout(request):
    auth_logout(request)
    messages.success(request, "You have been logged out successfully.")
    return redirect('tutor_login')


def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST, request.FILES)
        if form.is_valid():

            user = User.objects.create_user(
                username=form.cleaned_data['username'],
                password=form.cleaned_data['password'],
                email=form.cleaned_data['email']
            )

            role = form.cleaned_data['role']

            # Create Profile
            profile = UserProfile.objects.create(
                user=user,
                name=form.cleaned_data['name'],
                contact=form.cleaned_data['contact'],
                batch=form.cleaned_data['batch'] if role == "student" else None,
                image=form.cleaned_data['image'],
                role=role
            )

            # If Student — create Student model
            if role == "student":
                Student.objects.create(
                    user=user,
                    name=form.cleaned_data['name'],
                    contact=form.cleaned_data['contact'],
                    email=form.cleaned_data['email'],
                    batch=form.cleaned_data['batch'],
                    image=form.cleaned_data['image']
                )

            # If Tutor — create Tutor model
            elif role == "tutor":
                Tutor.objects.create(
                    user=user,
                    name=form.cleaned_data['name'],
                    contact=form.cleaned_data['contact'],
                    email=form.cleaned_data['email'],
                    expertise=request.POST.get("expertise", ""),
                    image=form.cleaned_data['image']
                )

            messages.success(request, "Registration successful!")
            return redirect('tutor_login')

    else:
        form = RegisterForm()

    return render(request, 'register.html', {'form': form})


def student_dashboard(request):
    student = Student.objects.filter(user=request.user).first()

    if not student:
        messages.warning(request, "Student profile not found.")
        return redirect('home')

    attendance_records = Attendance.objects.filter(
        student=student
    ).order_by('-date')

    present_days = attendance_records.filter(status='Present').count()
    absent_days = attendance_records.filter(status='Absent').count()

    context = {
        'student': student,
        'attendance_records': attendance_records,
        'present_days': present_days,
        'absent_days': absent_days,
    }

    return render(request, "student_dashboard.html", context)


def mark_attendance(request, batch_id):
    batch = get_object_or_404(Batch, batch_id=batch_id)
    students = batch.student_set.all()   # FIXED
    today = timezone.now().date()

    if request.method == 'POST':
        for student in students:
            status = request.POST.get(str(student.id))
            if status:
                Attendance.objects.update_or_create(
                    student=student,
                    batch=batch,
                    date=today,
                    defaults={'status': status}
                )
        messages.success(request, "Attendance marked successfully!")
        return redirect('batchsview', batch_id=batch.batch_id)   

    return render(request, 'mark_attendance.html', {
        'batch': batch,
        'students': students,
        'today': today,
    })

def weekly_report(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    batch = student.batch

    today = timezone.now().date()
    start_date = today - timedelta(days=7)

    attendance = Attendance.objects.filter(
        student=student,
        date__range=(start_date, today)
    ).order_by('date')

    return render(request, "attendance_weekly.html", {
        "student": student,
        "batch": batch,
        "attendance": attendance
    })



def monthly_report(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    today = timezone.now().date()
    month_start = date(today.year, today.month, 1)
   
    next_month = (month_start.replace(day=28) + timedelta(days=4))
    month_end = next_month - timedelta(days=next_month.day)

    records = Attendance.objects.filter(student=student, date__range=[month_start, month_end]).order_by('date')

    summary = {
        'Present': records.filter(status='Present').count(),
        'Absent': records.filter(status='Absent').count(),
        'Holiday': records.filter(status='Holiday').count(),
        'Total': records.count()
    }

    return render(request, 'attendance_monthly.html', {
        'student': student,
        'records': records,
        'summary': summary,
        'month_start': month_start,
        'month_end': month_end
    })


def login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)

        if user is not None:
            auth_login(request, user)
            return redirect('student_dashboard')
        else:
            messages.error(request, "Invalid username or password.")

    return render(request, 'login.html')

def student_logout(request):
    auth_logout(request)
    messages.success(request, "You have been logged out successfully.")
    return redirect('student_login')


def home(request):
    total_batches = Batch.objects.count()
    total_students = Student.objects.count()
    total_attendance = Attendance.objects.count()
    total_tutors = Tutor.objects.count()
    today = timezone.now().date()
    today_present = Attendance.objects.filter(date=today, status='Present').count()

    context = {
        'total_batches': total_batches,
        'total_students': total_students,
        'total_attendance': total_attendance,
        'total_tutors': total_tutors,
    }
    return render(request, 'home.html', context)



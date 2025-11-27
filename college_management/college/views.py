from django.shortcuts import render,redirect
from django.http import HttpResponse
from django.template import loader
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate, login,logout
from django.contrib.auth.decorators import login_required
from .models import Teacher, Department,Student
from django.contrib.auth.hashers import check_password
from .forms import LoginForm  
from django.contrib.auth import update_session_auth_hash

# Create your views here.
def home(request):
   x=loader.get_template('home.html')
   return HttpResponse(x.render())
def admin_panel(request):
    return render(request, 'admin_page.html')


def signup_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if password != confirm_password:
           messages.error(request, "Passwords do not match.")
           return redirect('signup')
        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists.")
            return redirect('signup')
        if User.objects.filter(email=email).exists():
            messages.error(request, "email already exists.")
            return redirect('signup')
        user = User.objects.create_user(username=username, password=password,email=email)
        user.is_superuser = True
        user.is_staff = True
 
        user.save()
        messages.success(request, "Signup successful! Please login.")

        return redirect('signup')

    return render(request, 'admin_signup.html')





# import the LoginForm

def login_view(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']

            user = authenticate(request, username=username, password=password)

            if user is not None:
                if user.is_superuser and user.is_active:
                    login(request, user)
                    return redirect('admin_dashboard')
                elif user.is_staff and  user.is_active:
                    login(request, user)
                    return redirect('teacher_dashboard')
                elif user.is_active:
                    login(request, user)
                    return redirect('student_dashboard')
                else:
                    messages.error(request, "Account inactive. Please wait for admin approval.")
                    return redirect('login')
            else:
                try:
                    user_obj = User.objects.get(username=username)
                    if check_password(password, user_obj.password):
                        if not user_obj.is_active:
                            messages.error(request, "Please wait for admin approval.")
                        else:
                            messages.error(request, "Invalid login. Please contact admin.")
                    else:
                        messages.error(request, "Invalid username or password.")
                except User.DoesNotExist:
                    messages.error(request, "Invalid username or password.")
                return redirect('login')
    else:
        form = LoginForm()

    return render(request, 'login.html', {'form': form})

@login_required
def admin_dashboard(request):
    return render(request, 'admin_dashboard.html')
def student_panel(request):
    return render(request, 'student_page.html')
def logout_view(request):
    logout(request)
    return redirect('login')


def add_department(request):
    if request.method == 'POST':
        name = request.POST.get('department_name')
        if Department.objects.filter(name=name).exists():
            messages.error(request, "Department already exists.")
        else:
            Department.objects.create(name=name)
            messages.success(request, "Department added successfully.")
        return redirect('add_department')
    return render(request, 'add_department.html')



def student_registration(request):
    if request.method == 'POST':
        print("Form submitted")
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')
        place = request.POST.get('place')
        address = request.POST.get('address')
        phone_no = request.POST.get('phone_no')
        department_id = request.POST.get('department_id')
        print("Username:", username) 

        if password != confirm_password:
            messages.error(request, "Passwords do not match.")
            return redirect('student_registration')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists.")
            return redirect('student_registration')

        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already exists.")
            return redirect('student_registration')

        # Create user with is_active=False
        user = User.objects.create_user(username=username, password=password, email=email)
        user.is_active = False
        user.save()

        department = Department.objects.get(id=department_id)

        Student.objects.create(
            user=user,
            place=place,
            address=address,
            phone_no=phone_no,
            department=department
        )

        messages.success(request, "Registration successful. Please wait for admin approval.")
        return redirect('login')  # or student panel login

    departments = Department.objects.all()
    return render(request, 'student_registration.html', {'departments': departments})



def teacher_page(request):
    return render(request, 'teacher_page.html')



from django.db import IntegrityError

def teacher_registration_view(request):
    departments = Department.objects.all()

    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']
        confirm_password = request.POST.get('confirm_password')
        phone_no = request.POST['phone_no']
        department_id = request.POST['department_id']

        # Validate passwords
        if password != confirm_password:
            messages.error(request, "Passwords do not match.")
            return render(request, 'teacher_registration.html', {'departments': departments})

        # Try block to catch database error
        try:
            if User.objects.filter(username=username).exists():
                messages.error(request, "Username already exists.")
                return render(request, 'teacher_registration.html', {'departments': departments})

            user = User.objects.create_user(username=username, email=email, password=password)
            user.is_staff = True
            user.save()

            department = Department.objects.get(id=department_id)
            Teacher.objects.create(user=user, phone_no=phone_no, department=department)

            messages.success(request, "Teacher registered successfully.")
            return redirect('login')

        except IntegrityError:
            messages.error(request, "User already exists or invalid data. Please try again.")
            return render(request, 'teacher_registration.html', {'departments': departments})

    return render(request, 'teacher_registration.html', {'departments': departments})

@login_required
def student_dashboard(request):
    student = Student.objects.get(user=request.user)
    return render(request, 'student_dashboard.html', {'student': student})
    
@login_required
def teacher_dashboard(request):
    return render(request, 'teacher_dashboard.html')
from django.contrib.admin.views.decorators import staff_member_required



def admin_view_student(request):
    # Fetch students with inactive user accounts
    pending_students = Student.objects.filter(user__is_active=False)
    return render(request, 'student_not_approvedlist.html', {'pending_students': pending_students})
from django.http import HttpResponseRedirect
from django.urls import reverse



def approve_student(request, student_id):
    try:
        student = Student.objects.get(id=student_id)
        user = student.user
        user.is_active = True
        user.save()
        messages.success(request, f"Student {user.username} approved successfully.")
    except Student.DoesNotExist:
        messages.error(request, "Student not found.")

    return HttpResponseRedirect(reverse('admin_view'))

@login_required
def view_student_profile(request):
    student = Student.objects.get(user=request.user)
    return render(request, 'student_myprofile.html', {'student': student})


@login_required
def update_student_profile(request):
    student = Student.objects.get(user=request.user)
    departments = Department.objects.all()

    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')
        place = request.POST.get('place')
        phone_no = request.POST.get('phone_no')
        address = request.POST.get('address')
        department_id = request.POST.get('department')

        # Validate password if provided
        user = request.user
        user.username = username
        user.email = email
        if password:
            if password == confirm_password:
                user.set_password(password)
                user.save()
                update_session_auth_hash(request, user)
            else:
                messages.error(request, "Passwords do not match.")
                return redirect('update_student_profile')
        else:
            
# Update User fields
            
            user.save()

        # Update Student fields
        student.place = place
        student.phone_no = phone_no
        student.address = address

        try:
            department = Department.objects.get(id=department_id)
            student.department = department
        except Department.DoesNotExist:
            messages.error(request, "Selected department does not exist.")
            return redirect('update_student_profile')

        student.save()

        messages.success(request, "Profile updated successfully.")
        return redirect('view_student_profile')

    # GET request just render form
    return render(request, 'update_student_profile.html', {
        'student': student,
        'departments': departments,
    })




@login_required
def teachers_same_department(request):
    student = Student.objects.get(user=request.user)
    teachers = Teacher.objects.filter(department=student.department)
    return render(request, 'samedepartment_teachers.html', {'teachers': teachers, 'student': student})

@login_required
def view_teacher_profile(request):
    
        teacher = Teacher.objects.get(user=request.user)
        return render(request, 'teacher_profile.html', {'teacher': teacher})

@login_required
def update_teacher_profile(request):
    teacher = Teacher.objects.get(user=request.user)
    departments = Department.objects.all()

    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        phone_no = request.POST.get('phone_no')
        department_id = request.POST.get('department')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        teacher.phone_no = phone_no
        teacher.department = Department.objects.get(id=department_id)
        teacher.save()

        user = teacher.user
        user.email = email
        user.username = username

        if password:
            if password == confirm_password:
                user.set_password(password)
                user.save()
                update_session_auth_hash(request, user)
            else:
                messages.error(request, "Passwords do not match.")
                return redirect('update_teacher_profile')
        else:
            user.save()

        messages.success(request, "Profile updated successfully.")
        return redirect('view_teacher_profile')

    return render(request, 'updateprofile_teacher.html', {
        'teacher': teacher,
        'departments': departments
    })







@login_required
def same_department_students(request):
    teacher = Teacher.objects.get(user=request.user)
    department = teacher.department
    students = Student.objects.filter(department=department, user__is_active=True)

    return render(request, 'samedepartment_students.html', {
        'students': students,
        'department': department
    })




def admin_teacherview(request):
    teachers = Teacher.objects.all()
    return render(request, 'allteachersview.html', {
        'teachers': teachers,
    })




def delete_teacher(request, teacher_id):
   
    teacher = Teacher.objects.get(id=teacher_id)
    if request.method == 'POST':
        teacher.user.delete()  # Deletes the related user too
        messages.success(request, "Teacher deleted successfully.")

        return redirect('admin_teacherview')

def approved_students_view(request):
    students = Student.objects.filter(user__is_active=True)
    return render(request, 'approvedstudent.html', {'students': students})



def delete_student(request, student_id):
    try:
        student = Student.objects.get(id=student_id)
        if request.method == 'POST':
            student.user.delete()  # This will delete the related User and the Student
            messages.success(request, "Student account deleted successfully.")
    except Student.DoesNotExist:
        messages.error(request, "Student not found.")
    
    return redirect('approved_students')  # Replace with your actual approved student view name


def about_us(request):
    return render(request, 'about_us.html')

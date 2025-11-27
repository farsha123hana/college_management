"""
URL configuration for college_management project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from college import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('admin-page/', views.admin_panel, name='admin_page'),
    path('signup/', views.signup_view, name='signup'),
    path('login/', views.login_view, name='login'),
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('student/', views.student_panel, name='student_page'),
    path('logout/', views.logout_view, name='logout'),
    path('add-department/', views.add_department, name='add_department'),
     path('student-registration/', views.student_registration, name='student_registration'),
    path('teacher/', views.teacher_page, name='teacher_page'),
    path('teacher_register/', views.teacher_registration_view, name='teacher_registration'),
    path('student/dashboard/', views.student_dashboard, name='student_dashboard'),
    path('teacher/dashboard/', views.teacher_dashboard, name='teacher_dashboard'),
    path('admin_studentview/', views.admin_view_student, name='admin_view'),
    path('admin_approve_student/<int:student_id>/', views.approve_student, name='approve_student'),
    path('student_profile', views.view_student_profile, name='view_student_profile'),
    path('student_profileupdate/', views.update_student_profile, name='update_student_profile'),
    
    path('student_departmentteachers/', views.teachers_same_department, name='teachers_same_department'),
    path('teacher_profile/', views.view_teacher_profile, name='view_teacher_profile'),
    path('teacher_profileupdate/', views.update_teacher_profile, name='update_teacher_profile'),
   
    path('teacher_students/', views.same_department_students, name='same_department_students'),
    path('view_teacher/', views.admin_teacherview, name='admin_teacherview'),

    path('delete_teacher/<int:teacher_id>/', views.delete_teacher, name='delete_teacher'),

     path('about/', views.about_us, name='about_us'),
     path('admin_approved-students/', views.approved_students_view, name='approved_students'),
    path('admin_delete-student/<int:student_id>/', views.delete_student, name='delete_student'),





]

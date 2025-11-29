from django.urls import path
from . import views
from .views import register_view, tutor_dashboard, student_dashboard


urlpatterns = [

    path('',views.home,name='home'),
    path('batches/', views.batch_list, name='batch_list'),
    path('batches/add/', views.batch_create, name='batch_create'),
    path('batches/<int:batch_id>/edit/', views.batch_update, name='batch_update'),
    path('batches/<int:batch_id>/delete/', views.batch_delete, name='batch_delete'),
    path('batchsview/<int:batch_id>/', views.batchsview, name='batchsview'),


    path('tutors/', views.tutor_list, name='tutor_list'),
    path('tutors/add/', views.tutor_create, name='tutor_create'),
    path('tutors/<int:id>/edit/', views.tutor_update, name='tutor_update'),
    path('tutors/<int:id>/delete/', views.tutor_delete, name='tutor_delete'),
    path('tutorsview/<int:id>/', views.tutorsview, name='tutorsview'),

    path('student/login/', views.tutor_login, name='tutor_login'),
    path('student/logout/', views.tutor_logout, name='tutor_logout'),
    path('student/register/', views.tutor_register, name='tutor_register'),
    path('student/dashboard/', views.tutor_dashboard, name='tutor_dashboard'),



    path('students/add/', views.student_create, name='student_create'),
    path('students/<int:id>/edit/', views.student_update, name='student_update'),
    path('students/<int:id>/delete/', views.student_delete, name='student_delete'),


    path("register/", register_view, name="register"),
    path("tutor/", tutor_dashboard, name="tutor_dashboard"),
    path("student/dashboard/", student_dashboard, name="student_dashboard"),
    path('student/login/', views.login, name='login'),
    path('student/logout/', views.student_logout, name='student_logout'),

    path('attendance/mark/<int:batch_id>/', views.mark_attendance, name='mark_attendance'),
    path('attendance/<int:student_id>/weekly/', views.weekly_report, name='weekly_report'),
    path('attendance/<int:student_id>/monthly/', views.monthly_report, name='monthly_report'),

]
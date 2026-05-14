from django.urls import path
from . import views

urlpatterns = [
    path('', views.login_page, name='login'),
    path('home/', views.home_page, name='home'),
    path('logout/', views.logout_view, name='logout'),

    path('register/', views.register_student, name='register'),
    path('students/', views.students_page, name='students'),

    path('authorize/<int:id>/', views.authorize_student, name='authorize_student'),

    path('attendance/', views.attendance_page, name='attendance'),

    # IMPORTANT
    path('mark_attendance/', views.mark_attendance, name='mark_attendance'),

    path('records/', views.records_page, name='records'),
]
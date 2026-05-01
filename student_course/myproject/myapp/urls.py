from django.urls import path
from . import views

urlpatterns = [
    path('', views.course_list, name='course_list'),
    path('add/', views.add_course, name='add_course'),
    path('enroll/<int:pk>/', views.enroll, name='enroll'),
    path('student/<int:pk>/', views.student_courses, name='student_courses'),
]
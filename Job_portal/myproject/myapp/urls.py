from django.urls import path

from .views import *

urlpatterns= [

    #api
    path('api/companies/',CompanyListCreateView.as_view()),
    path('api/companies/<int:pk>/',CompanyDetailView.as_view()),

    #JOB Portal

    path('',JobListView.as_view(),name='job_list'),
    path('add/',JobCreateView.as_view(), name='add_job'),
    path('detail/<int:pk>/', JobDetailView.as_view(),name='job_detail'),
    ]
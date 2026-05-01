#REST API
from django.shortcuts import render
from rest_framework import generics 
from .serializers import CompanySerializer

#Django-view (JobPost -CBV)
from django.views.generic import *
from django.urls import reverse_lazy
from .models import JobPost ,Company
# Create your views here.

#REST API
class CompanyListCreateView(generics.ListCreateAPIView):
    queryset = Company.objects.all()
    serializer_class=CompanySerializer

class CompanyDetailView(generics.RetrieveUpdateAPIView):
    queryset = Company.objects.all()
    serializer_class =CompanySerializer

#Django view (jonPost)

class JobCreateView(CreateView):
    model=JobPost
    fields =['title','description','location','salary','company']
    template_name = 'add_job.html'
    success_url = reverse_lazy('job_list')

class JobListView(ListView):
    model = JobPost
    template_name = 'job_list.html'
    context_object_name = 'jobs'

    def get_queryset(self):
        queryset =super().get_queryset()
        company_id =self.request.GET.get('company')

        if company_id:
            queryset =queryset.filter(company_id=company_id)

        return queryset

    def get_context_data(self,**kwargs):
        context =super().get_context_data(**kwargs)
        context['companies'] =Company.objects.all()
        return context

class JobDetailView(DetailView):
    model = JobPost
    template_name = 'job_detail.html'
    context_object_name ='job'
    
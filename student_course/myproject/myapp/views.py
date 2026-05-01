from django.shortcuts import render,redirect,get_object_or_404
from .models import Course, Student

# Create your views here.

#Add Course
# plain html 
def add_course(request):
    if request.method == "POST":
        name = request.POST.get('name')
        description = request.POST.get('description')
        duration = request.POST.get('duration')

        Course.objects.create(
            name=name,
            description=description,
            duration=duration
        )
        return redirect('course_list')
    return render(request,'add_course.html')

#list Courses

def course_list(request):
    courses = Course.objects.all()
    return render(request,'course_list.html',{'courses':courses})

#enroll std

def enroll(request,pk):
    course =get_object_or_404(Course,pk=pk)

    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        contact = request.POST.get('contact')

        student= Student.objects.create(
            name=name,
            email=email,
            contact_number=contact
        )
        
        student.courses.add(course)
        return render(request,'success.html',{'course':course})
    
    return render(request,'enroll.html',{'course':course})

#show Student Enrollment

def student_courses(request,pk):
    student = get_object_or_404(Student,pk=pk)
    courses = student.courses.all()

    return render(request, 'student_corses.html',{
        'student':student,
        'courses':courses
    })
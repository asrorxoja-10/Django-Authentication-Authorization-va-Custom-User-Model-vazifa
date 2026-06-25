from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required, permission_required
from .models import Course
#salom qarab turing nima bo'lishi qanday push qilishni 
@login_required
def course_list(request):
    courses = Course.objects.all()
    return render(request, 'courses/course_list.html', {'courses': courses})

@login_required
@permission_required("courses.add_course", raise_exception=True)
def course_create(request):
    if request.method == "POST":
        title = request.POST.get('title')
        description = request.POST.get('description')
        Course.objects.create(title=title, description=description, created_by=request.user)
        return redirect('course_list')
    return render(request, 'courses/course_create.html')
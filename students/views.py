
from django.shortcuts import render, redirect, get_object_or_404
from .models import Student

# Display student records
def student_list(request):
    students = Student.objects.all()
    return render(request, 'students/student_list.html',
                  {'students': students})

# Add student
def add_student(request):
    if request.method == 'POST':
        Student.objects.create(
            name=request.POST['name'],
            roll_number=request.POST['roll_number'],
            email=request.POST['email'],
            department=request.POST['department']
        )
        return redirect('student_list')

    return render(request, 'students/add_student.html')

# Edit student
def edit_student(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == 'POST':
        student.name = request.POST['name']
        student.roll_number = request.POST['roll_number']
        student.email = request.POST['email']
        student.department = request.POST['department']
        student.save()
        return redirect('student_list')

    return render(request, 'students/edit_student.html',
                  {'student': student})

# Delete student
def delete_student(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == 'POST':
        student.delete()
        return redirect('student_list')

    return render(request, 'students/delete_student.html',
                  {'student': student})
# Create your views here.

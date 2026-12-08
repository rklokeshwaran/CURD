from django.shortcuts import render,redirect,get_object_or_404
from .models import Student
def home(request):
    students = Student.objects.all()
    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        if name:
            Student.objects.create(name=name)
        return redirect("home")
    return render(request, "home.html", {"students": students})
def edit(request, id):
    student = get_object_or_404(Student, id=id)
    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        if name:
            student.name = name
            student.save()
        return redirect("home")
    return render(request, "edit.html", {"student": student})
def delete(request, id):
    student = get_object_or_404(Student, id=id)
    if request.method == "POST":
        student.delete()
    return redirect("home")
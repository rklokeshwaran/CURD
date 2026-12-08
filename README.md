# EX.No: 03 DEVELOP A DJANGO-BASED CRUD APPLICATION
## Date:
## AIM

To develop a Django-based web application that performs CRUD (Create, Read, Update, and Delete) operations on student records.

## ALGORITHM

1. Create a Django project and an application.
2. Define the `Student` model with the required fields (Name and Email).
3. Run migrations to create the database table.
4. Configure URL routing for Home, Add, Update, and Delete operations.
5. Create the `home()` view to retrieve and display all student records.
6. Create the `add()` view to insert a new student record into the database.
7. Create the `update()` view to modify an existing student record using its ID.
8. Create the `delete()` view to remove a student record using its ID.
9. Design the HTML page with separate forms/buttons for Add, View, Update, and Delete operations.
10. Run the Django development server and perform all CRUD operations through the web browser.

## PROGRAM
'''
pip install django
django-admin startproject myproject
cd myproject
python manage.py startapp students
settings.py
INSTALLED_APPS = [
    # Keep all default Django apps
    'students',
]
models.py
from django.db import models
class Student(models.Model):
    name = models.CharField(max_length=100)
    def __str__(self):
        return self.name
students/views.py
from django.shortcuts import render, redirect, get_object_or_404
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
students/urls.py
from django.urls import path
from . import views
urlpatterns = [
    path('', views.home, name='home'),
    path('edit/<int:id>/', views.edit, name='edit'),
    path('delete/<int:id>/', views.delete, name='delete'),
]
urls.py
from django.urls import path
from . import views
urlpatterns = [
    path('', views.home, name='home'),
    path('edit/<int:id>/', views.edit, name='edit'),
    path('delete/<int:id>/', views.delete, name='delete'),
]
template
home.html
<h2>Student CRUD Application</h2>
<form method="POST">
    {% csrf_token %}
    <input type="text" name="name" placeholder="Student name" required>
    <button type="submit">Add Student</button>
</form>
<hr>
{% for student in students %}
    <p>
        {{ student.name }}
        <a href="{% url 'edit' student.id %}">Edit</a>
        <form method="POST" action="{% url 'delete' student.id %}"
              style="display:inline">
            {% csrf_token %}
            <button type="submit">Delete</button>
        </form>
    </p>
{% empty %}
    <p>No students found.</p>
{% endfor %}
edit.html
<!DOCTYPE html>
<html>
    <head>
        <title>Student Management system</title>
    </head>
    <body>
        <h2>Edit Student</h2>
<form method="POST">
    {% csrf_token %}
    <input type="text" name="name"
           value="{{ student.name }}" required>
    <button type="submit">Update</button>
</form>
<a href="{% url 'home' %}">Back</a>
    </body>
</html>
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
'''


## OUTPUT

![alt text](image.png)
![alt text](studentproject/image.png)
## RESULT

A Django-based CRUD web application was successfully developed to perform Create, Read, Update, and Delete operations on student records using SQLite as the backend database.



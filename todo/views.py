from django.shortcuts import render , redirect
from .models import Task

def home(request):
    tasks = Task.objects.all()
    return render(request , "todo/home.html" , {"tasks" : tasks})


def add_task(request):
    if request.method == "POST":
        title = request.POST.get("title")
        description = request.POST.get("description")
        Task.objects.create(title = title , description = description,  completed = False)

        return redirect("home")
    
    return render(request , 'todo/add_task.html')

def update_task(request , task_id):
    task = Task.objects.get(id = task_id)
    if request.method == "POST":
        task.title = request.POST["title"]
        task.description = request.POST.get("description" , "")
        task.completed = 'completed' in request.POST
        task.save()

        return redirect("home")
    
    return render(request , 'todo/update_task.html' , {"task" :task})

def delete_task(request , task_id):
    task = Task.objects.get(id = task_id)
    task.delete()
    return redirect("home")

def toggle_task(request, task_id):
    task = Task.objects.get(id=task_id)
    task.completed = not task.completed
    task.save()
    return redirect('home')

def about(request):
    return render(request , "todo/about.html")

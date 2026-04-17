import datetime

from django.shortcuts import get_object_or_404
# Update view for editing a todo

from django.shortcuts import render, redirect
from .models import Todo

# Create your views here.
def index(request):
    todos = Todo.objects.all()
    return render(request, 'todos/index.html', {'todos': todos})


def add(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')
        completed = False
        pub_date = datetime.datetime.now()
        if title:
            Todo.objects.create(title=title, description=description or "", completed=completed, pub_date=pub_date)
            return redirect('todos:index')
    return render(request, 'todos/add.html')

def update(request, todo_id):
    todo = get_object_or_404(Todo, id=todo_id)
    if request.method == 'POST':
        todo.title = request.POST.get('title', todo.title)
        todo.description = request.POST.get('description', todo.description)
        # Set completed as boolean: checked -> True, unchecked -> False
        todo.completed = 'completed' in request.POST
        todo.save()
        return redirect('todos:index')
    return render(request, 'todos/update.html', {'todo': todo})

def delete(request, todo_id):
    todo = get_object_or_404(Todo, id=todo_id)
    if request.method == 'POST':
        todo.delete()
        return redirect('todos:index')
    return render(request, 'todos/delete.html', {'todo': todo})
    
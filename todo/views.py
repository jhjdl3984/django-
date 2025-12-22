from django.shortcuts import render, redirect, reverse

from todo.models import Todo
from todo.forms import TodoForm

def todo_list(request):
    todos = Todo.objects.filter(complete=False)
    return render(request, 'todo/todo_list.html', {'todos': todos})

def todo_detail(request, pk):
    todo = Todo.objects.get(id=pk)
    return render(request, 'todo/todo_detail.html', {'todo': todo})

def todo_post(request):
    form = TodoForm(request.POST or None)

    if request.method == "POST":
        if form.is_valid():
            todo = form.save(commit=False)
            todo.save()
            
            return redirect(reverse('todo_list'))
    
    context = {
        'form': form
    }
    return render(request, 'todo/todo_post.html', context)

def todo_edit(request, pk):
    todo = Todo.objects.get(id=pk)
    form = TodoForm(request.POST or None, instance=todo)

    if request.method == "POST":
        if form.is_valid():
            todo = form.save(commit=False)
            todo.save()
            
            return redirect(reverse('todo_detail', kwargs={'pk': todo.id}))
        
    context = {
        'form': form
    }
    return render(request, 'todo/todo_post.html', context)

def done_list(request):
    todos = Todo.objects.filter(complete=True)
    return render(request, 'todo/done_list.html', {'todos': todos})

def todo_done(request, pk):
    todo = Todo.objects.get(id=pk)
    todo.complete = True
    todo.save()
    
    return redirect(reverse('todo_list'))
    
        

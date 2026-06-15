from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import ServiceForm
from .models import Service


def seller_required(func):
    def wraper(request, *args, **kwargs):
        if request.user.is_authenticated and request.user.user_type == 'seller':
            return func(request, *args, **kwargs)
        else:
            messages.error(request, "You are not authorized to access this page.")
            return redirect('home')
    return wraper



@login_required
@seller_required
def add_service(request):
    if request.method == "POST":
        form = ServiceForm(request.POST,  request.FILES)

        if form.is_valid():
            service = form.save(commit= False)
            service.seller = request.user
            service.save()
            return redirect('home')
    else:
        form = ServiceForm()
    
    return render(request, 'add_service.html', {'form': form})

@login_required
def show_detail(request, id):
    service = get_object_or_404(Service, id=id)
    related_services = Service.objects.filter( category=service.category).exclude(id=service.id)

    return render (request, 'show_detail.html', {'service':service, 'related_services':related_services})
        
@login_required
@seller_required
def edit_service(request, id):
    service = get_object_or_404(Service, id=id, seller = request.user)

    if request.method == 'POST':
        form = ServiceForm(request.POST,  request.FILES, instance=service)
        if form.is_valid():
            form.save()
            return redirect('show_detail', id = service.id)
    else:
        form = ServiceForm(instance=service)
    
    return render(request, 'edit_service.html', {'form':form})

@login_required
@seller_required
def delete_service(request, id):
    service = get_object_or_404(Service, id=id, seller = request.user)

    if request.method == 'POST':
        service.delete()
        return redirect('home')
    
    return render(request, 'confirm_delete.html', {'service':service})


    
from django.shortcuts import render, redirect
from .forms import RegisterForm
from .models import User


def register(request):
    if request.method =='POST':
        form = RegisterForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = RegisterForm(request.POST)
    
    return render(request, 'register.html', {'form':form})

# **** المطلوب ***
# 1. get = عرض البيانات
# 2. update = تعديل بيانات المستخدم
# 3. change_password  = تغيير
# 4.register_user= إنشاء حساب جديد



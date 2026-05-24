from django.contrib import messages
from django.contrib.auth import logout
from django.shortcuts import render, redirect
from auth_projectapp.models import LoginTable, UserProfile

# Create your views here.

def register_user(request):
    user_profile=UserProfile()
    login_table=LoginTable()

    if request.method=='POST':
        user_profile.username = request.POST['username']
        user_profile.password = request.POST['password']
        user_profile.password1 = request.POST['password1']

        login_table.username=request.POST['username']
        login_table.password=request.POST['password']
        login_table.password1 = request.POST['password1']

        login_table.type='user'

        if request.POST['password'] == request.POST['password1']:
            user_profile.save()
            login_table.save()

            messages.success(request,'User successfully registered')
            return redirect('login')
        else:
            messages.warning(request,'Passwords do not match')
            return redirect('register')
    return render(request,'register.html')

def login_user(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = LoginTable.objects.filter(username=username,password=password,type='user').exists()
        try:
            if user is not None:
                user_details = LoginTable.objects.get(username=username,password=password)
                user_name = user_details.username
                user_type = user_details.type
                if user_type == 'user':
                    request.session['username'] = user_name
                    messages.success(request,'User successfully logged in')
                    return redirect('user_view')
                elif user_type == 'admin':
                    request.session['username'] = user_name
                    return redirect('admin_view')
                else:
                    messages.error(request,'Invalid role')
                    return redirect('login')
        except:
            messages.error(request,'Invalid Credentials')
            return redirect('login')

    return render(request,'login.html')
def admin_view(request):
    user_name=request.session['username']
    messages.success(request, 'admin successfully logged in')
    return render(request,'admin_view.html',{'user_name':user_name})
def user_view(request):
    user_name=request.session['username']
    return render(request,'user_view.html',{'user_name':user_name})
def logout_user(request):
    messages.success(request, 'logged out successfully ')
    logout(request)

    return redirect('login')




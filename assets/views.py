from django.shortcuts import render, redirect

# self created models from models.py

from assets.models import CrudMod, CrudSchoolMod
from django.contrib import messages

# for pagination
from django.core.paginator import EmptyPage, PageNotAnInteger, Paginator

# auth generated models for User Regiser, Login, authentica, logout
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout

# no direct access, login_required
from django.contrib.auth.decorators import login_required


# Create your views here.


from django.http import HttpResponse

def home(request):
    homeQuery = CrudSchoolMod.objects.all()

    context={'title':'Home - Django Project', 'homeArray':homeQuery}
    return render(request, 'home/home.html', context)


def crudCreate(request):
    if request.method == "POST":
        stu_name = request.POST.get('stu_name')
        stu_description = request.POST.get('stu_description')
        stu_image = request.FILES.get('stu_image')

        crudCreateQuery = CrudMod.objects.create(
            stu_name = stu_name,
            stu_description = stu_description,
            stu_image = stu_image,
        )
        messages.info(request, "Product has been uploaded. Upload another one!")
        return redirect('/create/')

    context={'title':'Create - Django Project'}
    return render(request, 'create/create.html', context)


@login_required(login_url='/login/')
def crudRead(request):
    crudReadQuery = CrudMod.objects.all()

    if request.GET.get('search'):
        crudReadQuery = crudReadQuery.filter(stu_name__icontains = request.GET.get('search'))

    #Pagination start
    page = request.GET.get('page', 1)
    paginator = Paginator(crudReadQuery, 3) # from django.core.paginator import EmptyPage, PageNotAnInteger, Paginator
    try:
        crudReadQuery = paginator.page(page)
    except PageNotAnInteger: # from django.core.paginator import EmptyPage, PageNotAnInteger, Paginator
        crudReadQuery = paginator.page(1)
    except EmptyPage: # from django.core.paginator import EmptyPage, PageNotAnInteger, Paginator
        crudReadQuery = paginator.page(paginator.num_pages)
    #Pagination end

    context={'title':'Read - Django Project', 'crudReadArray':crudReadQuery}
    return render(request, 'read/read.html', context)


def crudUpdate(request, id):
    crudUpdateQuery = CrudMod.objects.get(id = id)

    if request.method == "POST":
        crudUpdateForm = request.POST
        stu_name = crudUpdateForm.get('stu_name')
        stu_description = crudUpdateForm.get('stu_description')
        stu_image = request.FILES.get('stu_image')

        crudUpdateQuery.stu_name = stu_name
        crudUpdateQuery.stu_description = stu_description

        if stu_image:
            crudUpdateQuery.stu_image = stu_image
            crudUpdateQuery.save()
            messages.info(request, "Data hasbeen Updated with Image successfully.")
            return redirect('/read/')
        else:
            crudUpdateQuery.save()
            messages.info(request, "Data hasbeen Updated successfully.")
            return redirect('/read/')

    context={'title':'Update - Django Project', 'crudUpdateArray':crudUpdateQuery}
    return render(request, 'update/update.html', context)


def crudDelete(request, id):
    crudDeleteQuery = CrudMod.objects.get(id = id)
    crudDeleteQuery.delete()
    messages.info(request, "Row has been deleted successfully.")
    return redirect('/read/')


def thankyou(request):
    
    context={'title':'Thank you - Django Project'}
    return render(request, 'commons/thankyou.html', context)


def crudRegister(request):
    if request.method == "POST":
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        username = request.POST.get('username')
        password = request.POST.get('password')

        if User.objects.filter(username = username):
            messages.warning(request, "Username already taken.")
            return redirect('/register/')

        user = User.objects.create(
            first_name = first_name,
            last_name = last_name,
            username = username,
        )
        user.set_password(password)
        user.save()
        messages.info(request, "Account created successfully.")
        return redirect('/login/')
    
    context={'title':'Register - Django Project'}
    return render(request, 'register/register.html', context)


def crudLogin(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        # 1 - if username not matched
        if not User.objects.filter(username = username).exists():
            messages.warning(request, "Username not found.")
            return redirect('/login/')

        # 2 - username matched, then authenticate
        user = authenticate(username = username, password = password)

        # 3 - if user not authenticate! if authenticate else will work.
        if user is None:
            messages.warning(request, "Invalid Password.")
            return redirect('/login/')
        else:
            login(request, user)
            messages.success(request, "Login done.")
            return redirect('/read/')

    context={'title':'Login - Django Project'}
    return render(request, 'login/login.html', context)

def crudLogout(request):
    logout(request)
    return redirect('/login/')
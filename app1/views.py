from django.shortcuts import render
from app1.models import Employee
from app1.forms import EmployeeForm
# Create your views here.

def employee_list(request):
    employees = Employee.objects.all()
    return render(request, 'home.html', {'employees': employees})

def add_employee(request):
    form=EmployeeForm()
    if request.method == 'POST':
        form = EmployeeForm(request.POST)
        if form.is_valid():
            form.save()
            return render('home1')
    return render(request, 'add_employee.html', {'form': form})
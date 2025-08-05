from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Employee, Asset
from .forms import EmployeeForm, AssetForm, AssignAssetForm  # ✅ IMPORTANT: ajouter AssignAssetForm

# ========= LOGIN =========
def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, 'Nom d’utilisateur ou mot de passe incorrect.')
    return render(request, 'login.html')

# ========= LOGOUT =========
def logout_view(request):
    logout(request)
    return redirect('login')

# ========= DASHBOARD =========
@login_required(login_url='login')
def dashboard(request):
    total_employees = Employee.objects.count()
    total_assets = Asset.objects.count()
    assets_in_use = Asset.objects.filter(status='in_use').count()

    recent_employees = Employee.objects.order_by('-id')[:3]
    recent_assets = Asset.objects.order_by('-id')[:3]

    status_in_use = assets_in_use
    status_available = Asset.objects.filter(status='available').count()
    status_damaged = Asset.objects.filter(status='damaged').count()

    context = {
        'employees_count': total_employees,
        'assets_count': total_assets,
        'assets_in_use': assets_in_use,
        'recent_employees': recent_employees,
        'recent_assets': recent_assets,
        'status_in_use': status_in_use,
        'status_available': status_available,
        'status_damaged': status_damaged,
    }
    return render(request, 'dashboard.html', context)

# ========= EMPLOYEES =========
@login_required(login_url='login')
def employee_list(request):
    employees = Employee.objects.all()
    return render(request, 'employees/list.html', {'employees': employees})

@login_required(login_url='login')
def employee_create(request):
    if request.method == 'POST':
        form = EmployeeForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('employee_list')
    else:
        form = EmployeeForm()
    return render(request, 'employees/form.html', {'form': form})

@login_required(login_url='login')
def employee_update(request, pk):
    employee = get_object_or_404(Employee, pk=pk)
    if request.method == 'POST':
        form = EmployeeForm(request.POST, instance=employee)
        if form.is_valid():
            form.save()
            return redirect('employee_list')
    else:
        form = EmployeeForm(instance=employee)
    return render(request, 'employees/form.html', {'form': form})

@login_required(login_url='login')
def employee_delete(request, pk):
    employee = get_object_or_404(Employee, pk=pk)
    if request.method == 'POST':
        employee.delete()
        return redirect('employee_list')
    return render(request, 'employees/confirm_delete.html', {'employee': employee})

@login_required(login_url='login')
def employee_detail(request, employee_id):
    employee = get_object_or_404(Employee, id=employee_id)
    assets = Asset.objects.filter(assigned_to=employee)
    return render(request, 'assets/employee_detail.html', {
        'employee': employee,
        'assets': assets,
    })

@login_required(login_url='login')
def employee_assets(request, employee_id):
    employee = get_object_or_404(Employee, id=employee_id)
    assets = Asset.objects.filter(assigned_to=employee)
    return render(request, 'employees/employee_assets.html', {
        'employee': employee,
        'assets': assets
    })

# ========= ASSETS =========
@login_required(login_url='login')
def asset_list(request):
    assets = Asset.objects.all()
    return render(request, 'assets/list.html', {'assets': assets})

@login_required(login_url='login')
def asset_create(request):
    if request.method == 'POST':
        form = AssetForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('asset_list')
    else:
        form = AssetForm()
    return render(request, 'assets/form.html', {'form': form})

@login_required(login_url='login')
def asset_update(request, pk):
    asset = get_object_or_404(Asset, pk=pk)
    if request.method == 'POST':
        form = AssetForm(request.POST, instance=asset)
        if form.is_valid():
            form.save()
            return redirect('asset_list')
    else:
        form = AssetForm(instance=asset)
    return render(request, 'assets/form.html', {'form': form})

@login_required(login_url='login')
def asset_delete(request, pk):
    asset = get_object_or_404(Asset, pk=pk)
    if request.method == 'POST':
        asset.delete()
        return redirect('asset_list')
    return render(request, 'assets/confirm_delete.html', {'asset': asset})

# ========= ASSIGN ASSET =========
@login_required(login_url='l    ogin')
def assign_asset(request, asset_id):
    asset = get_object_or_404(Asset, pk=asset_id)

    if request.method == 'POST':
        form = AssignAssetForm(request.POST, instance=asset)
        if form.is_valid():
            asset = form.save(commit=False)
            asset.status = 'in_use'  # ✅ Met à jour le statut
            asset.save()
            return redirect('asset_list')
    else:
        form = AssignAssetForm(instance=asset)

    return render(request, 'assets/assign_asset.html', {
        'form': form,
        'asset': asset
    })
from django.shortcuts import render, get_object_or_404
from .models import Asset, AssetAssignmentHistory

def asset_history(request, asset_id):
    asset = get_object_or_404(Asset, id=asset_id)
    history = AssetAssignmentHistory.objects.filter(asset=asset).order_by('-date_assigned')

    return render(request, 'inventory/asset_history.html', {
        'asset': asset,
        'history': history
    })

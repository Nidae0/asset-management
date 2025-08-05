from django import forms
from .models import Employee, Asset

class EmployeeForm(forms.ModelForm):
    class Meta:
        model = Employee
        fields = '__all__'

class AssetForm(forms.ModelForm):
    class Meta:
        model = Asset
        fields = '__all__'
        widgets = {
            'purchase_date': forms.DateInput(attrs={'type': 'date'}),
        }
from django import forms
from .models import Employee, Asset

class EmployeeForm(forms.ModelForm):
    class Meta:
        model = Employee
        fields = '__all__'

class AssetForm(forms.ModelForm):
    class Meta:
        model = Asset
        fields = '__all__'
        widgets = {
            'purchase_date': forms.DateInput(attrs={'type': 'date'}),
            
        }

class AssignAssetForm(forms.ModelForm):
    assigned_to = forms.ModelChoiceField(
        queryset=Employee.objects.all(),
        label="Affecter à l'employé",
        required=True,
        widget=forms.Select(attrs={"class": "form-control"})
    )

    class Meta:
        model = Asset
        fields = ['assigned_to']

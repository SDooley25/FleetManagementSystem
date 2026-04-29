from django import forms
from .models import StorageSite, Vehicle
from django.core.exceptions import ValidationError


class StorageSiteForm(forms.ModelForm):
    class Meta:
        model = StorageSite
        fields = '__all__'
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'address': forms.TextInput(attrs={'class': 'form-control'}),
            'postcode': forms.TextInput(attrs={'class': 'form-control'}),
            'max_vehicle_capacity': forms.NumberInput(attrs={'class': 'form-control'}),
            'has_repair_station': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'in_use_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'out_use_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['in_use_date'].required = False
        self.fields['out_use_date'].required = False

    def clean(self):
        cleaned_data = super().clean()
        in_use_date = cleaned_data.get('in_use_date')
        out_use_date = cleaned_data.get('out_use_date')

        if in_use_date and out_use_date and out_use_date < in_use_date:
            self.add_error('out_use_date', ValidationError("Out of use date cannot be before in use date."))


class VehicleForm(forms.ModelForm):
    main_storage_site = forms.ModelChoiceField(
        queryset=StorageSite.objects.all(),
        required=True,
        label="Main Storage Site",
        empty_label="Select a site",
        widget=forms.Select(attrs={'class': 'form-control'})
    )

    class Meta:
        model = Vehicle
        fields = '__all__'
        widgets = {
            'make': forms.TextInput(attrs={'class': 'form-control'}),
            'model': forms.TextInput(attrs={'class': 'form-control'}),
            'fuel_type': forms.Select(attrs={'class': 'form-select'}),
            'engine_size': forms.NumberInput(attrs={'class': 'form-control'}),
            'date_of_registration': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'last_mot_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'last_mot_mileage': forms.NumberInput(attrs={'class': 'form-control'}),
            'main_storage_site': forms.Select(attrs={'class': 'form-select'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['last_mot_date'].required = False
        self.fields['last_mot_mileage'].required = False

    def clean(self):
        cleaned_data = super().clean()
        reg_date = cleaned_data.get('date_of_registration')
        mot_date = cleaned_data.get('last_mot_date')

        if reg_date and mot_date and mot_date < reg_date:
            self.add_error('last_mot_date', ValidationError("Last MOT date cannot be before the date of registration."))


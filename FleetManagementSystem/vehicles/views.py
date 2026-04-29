from django.shortcuts import get_object_or_404, redirect
from FleetManagementSystem.FleetManagementSystem.utils import render_auto
from .models import StorageSite, Vehicle
from .forms import StorageSiteForm, VehicleForm
from django.contrib import messages
from django.contrib.auth.decorators import login_required, permission_required
from django.db import connection
import logging

logger = logging.getLogger(__name__)


@login_required
@permission_required("vehicles.view_storagesite")
def storage_site_list(request):
    sites = StorageSite.objects.all()
    print(sites.query)
    return render_auto(request, context={'sites': sites})


@login_required
@permission_required("vehicles.change_storagesite")
@permission_required("vehicles.add_storagesite")
def storage_site_edit(request, pk=None):
    site = get_object_or_404(StorageSite, pk=pk) if pk else None
    if request.method == 'POST':
        form = StorageSiteForm(request.POST, instance=site)
        if form.is_valid():
            try:
                form.save()
                messages.success(request,"Storage Site Saved")
                return redirect('storage_site_list')
            except:
                messages.error(request, "Saving Failed", "danger")
                return redirect('storage_site_list')
    else:
        form = StorageSiteForm(instance=site)

    return render_auto(request, context={'form': form, 'site': site})


@login_required
@permission_required('vehicles.delete_storagesite')
def storage_site_delete(request, pk=None):
    site = get_object_or_404(StorageSite, id=pk)
    if request.method == 'POST':
        try:
            site.delete()
            messages.success(request, f'Storage site "{site.name}" was deleted successfully.')
        except:
            messages.error(request, "Delete Failed", "danger")
            return redirect('storage_site_list')
    return redirect('storage_site_list')


@login_required
@permission_required("vehicles.view_vehicle")
def vehicle_list(request):
    vehicles = Vehicle.objects.all()
    return render_auto(request, context={'vehicles': vehicles})


@login_required
@permission_required("vehicles.change_vehicle")
@permission_required("vehicles.add_vehicle")
def vehicle_edit(request, pk=None):
    vehicle = get_object_or_404(Vehicle, pk=pk) if pk else None

    if request.method == 'POST':
        form = VehicleForm(request.POST, instance=vehicle)
        if form.is_valid():
            try:
                form.save()
                messages.success(request, "Vehicle Saved")
                return redirect('vehicle_list')
            except:
                messages.error(request, "Saving Failed", "danger")
                return redirect('vehicle_list')

    else:
        form = VehicleForm(instance=vehicle)

    return render_auto(request, context= {'form': form, 'vehicle': vehicle})


@login_required
@permission_required('vehicles.delete_vehicle')
def vehicle_delete(request, pk=None):
    vehicle = get_object_or_404(Vehicle, id=pk)
    if request.method == 'POST':
        try:
            vehicle.delete()
            messages.success(request, f'Vehicle was deleted successfully.')
            return redirect('vehicle_list')
        except:
            messages.error(request, "Saving Failed", "danger")
            return redirect('vehicle_list')
    return redirect('vehicle_list')

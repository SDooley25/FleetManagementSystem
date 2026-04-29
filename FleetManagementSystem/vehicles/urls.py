from django.urls import path
from .views import storage_site_list, storage_site_edit, vehicle_list, vehicle_edit, vehicle_delete, storage_site_delete

urlpatterns = [
    path('storage_site/list', storage_site_list, name='storage_site_list'),
    path('storage-sites/add/', storage_site_edit, name='add_storage_site'),
    path('storage-sites/edit/<uuid:pk>/', storage_site_edit, name='edit_storage_site'),
    path('storage-sites/delete/<uuid:pk>/', storage_site_delete, name='delete_storage_site'),
    path('', vehicle_list, name='vehicle_list'),
    path('add/', vehicle_edit, name='add_vehicle'),
    path('edit/<uuid:pk>/', vehicle_edit, name='edit_vehicle'),
    path('delete/<uuid:pk>/', vehicle_delete, name='delete_vehicle'),
]

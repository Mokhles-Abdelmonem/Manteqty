from django.urls import path
from .views import add_service, show_detail, edit_service, delete_service



urlpatterns = [
    path('add_service', add_service, name = 'add_service'),
    path('show_detail/<int:id>/', show_detail, name = 'show_detail'),
    path('edit_service/<int:id>/', edit_service, name = 'edit_service'),
    path('delete_service/<int:id>/', delete_service, name = 'delete_service'),

]
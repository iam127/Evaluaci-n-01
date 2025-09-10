from django.urls import path
from . import views

urlpatterns = [
    # Organizers
    path('organizadores/', views.organizer_list, name='organizer_list'),
    path('organizadores/nuevo/', views.organizer_create, name='organizer_create'),
    path('organizadores/<int:pk>/editar/', views.organizer_edit, name='organizer_edit'),
    path('organizadores/<int:pk>/eliminar/', views.organizer_delete, name='organizer_delete'),

    # Events
    path('', views.event_list, name='event_list'),
    path('eventos/nuevo/', views.event_create, name='event_create'),
    path('eventos/<int:pk>/editar/', views.event_edit, name='event_edit'),
    path('eventos/<int:pk>/eliminar/', views.event_delete, name='event_delete'),
]

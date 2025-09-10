from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Q
from .models import Organizer, Event
from .forms import OrganizerForm, EventForm


# --- CRUD ORGANIZER ---
def organizer_list(request):
    organizers = Organizer.objects.all()
    return render(request, 'gestor/organizer_list.html', {'organizers': organizers})


def organizer_create(request):
    if request.method == 'POST':
        form = OrganizerForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('organizer_list')
    else:
        form = OrganizerForm()
    return render(request, 'gestor/organizer_form.html', {'form': form})


def organizer_edit(request, pk):
    organizer = get_object_or_404(Organizer, pk=pk)
    if request.method == 'POST':
        form = OrganizerForm(request.POST, instance=organizer)
        if form.is_valid():
            form.save()
            return redirect('organizer_list')
    else:
        form = OrganizerForm(instance=organizer)
    return render(request, 'gestor/organizer_form.html', {'form': form})


def organizer_delete(request, pk):
    organizer = get_object_or_404(Organizer, pk=pk)
    if request.method == 'POST':
        organizer.delete()
        return redirect('organizer_list')
    return render(request, 'gestor/organizer_confirm_delete.html', {'organizer': organizer})


# --- CRUD EVENT + SEARCH ---
def event_list(request):
    q = request.GET.get('q', '')
    if q:
        events = Event.objects.filter(
            Q(nombre__icontains=q) |
            Q(lugar__icontains=q) |
            Q(organizador__nombre__icontains=q)
        ).select_related('organizador')
    else:
        events = Event.objects.all().select_related('organizador')

    return render(request, 'gestor/event_list.html', {'events': events, 'q': q})


def event_create(request):
    if request.method == 'POST':
        form = EventForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('event_list')
    else:
        form = EventForm()
    return render(request, 'gestor/event_form.html', {'form': form})


def event_edit(request, pk):
    event = get_object_or_404(Event, pk=pk)
    if request.method == 'POST':
        form = EventForm(request.POST, instance=event)
        if form.is_valid():
            form.save()
            return redirect('event_list')
    else:
        form = EventForm(instance=event)
    return render(request, 'gestor/event_form.html', {'form': form})


def event_delete(request, pk):
    event = get_object_or_404(Event, pk=pk)
    if request.method == 'POST':
        event.delete()
        return redirect('event_list')
    return render(request, 'gestor/event_confirm_delete.html', {'event': event})

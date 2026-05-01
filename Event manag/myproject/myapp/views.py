from django.shortcuts import render, get_object_or_404, redirect
from .models import Event, Attendee


# LIST EVENTS
def event_list(request):
    events = Event.objects.all()
    return render(request, 'event_list.html', {'events': events})


# EVENT DETAIL + REGISTER
def event_detail(request, pk):
    event = get_object_or_404(Event, pk=pk)

    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        contact = request.POST.get('contact')

        Attendee.objects.create(
            event=event,
            name=name,
            email=email,
            contact_number=contact
        )

        return render(request, 'success.html', {'event': event})

    return render(request, 'event_detail.html', {'event': event})
from django.http import HttpRequest, HttpResponse, JsonResponse
from django.shortcuts import render
from django.core import serializers
from rest_framework import generics
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from datetime import datetime
import json
from .serializers import BookingSerializer, MenuSerializer
from .models import Booking, Menu

class MenuItemsView(generics.ListCreateAPIView):
    permission_classes = [IsAuthenticated]
    
    queryset = Menu.objects.all()
    serializer_class = MenuSerializer

class SingleMenuItemView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Menu.objects.all()
    serializer_class = MenuSerializer
    
class BookingViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer

def index(request: HttpRequest) -> HttpResponse:
    return render(request, 'index.html', {})

def about(request):
    return render(request, 'about.html')

def book(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            booking_date = data['booking_date']
            existing = Booking.objects.filter(booking_date=booking_date).count()
            if existing >= 10: 
                return JsonResponse({
                    'status': 'error',
                    'message': 'Sorry, this time slot is fully booked. Please choose another time.'
                }, status=400)

            booking = Booking(
                name=data['name'],
                number_of_guests=data['number_of_guests'],
                booking_date=booking_date,
            )
            booking.save()
            return JsonResponse({'status': 'success'})
        except Exception as e:
            return JsonResponse({'status': 'error', 'message': str(e)}, status=400)
    return render(request, 'book.html')

def reservations(request: HttpRequest) -> HttpResponse:
    return render(request, 'reservations.html')

def menu(request):
    menu_items = Menu.objects.all()
    return render(request, 'menu.html', {'menu': {'menu': menu_items}})

def menu_item(request, pk):
    item = Menu.objects.get(pk=pk)
    return render(request, 'menu_item.html', {'menu_item': item})

def bookings_api(request):
    date = request.GET.get('date', datetime.today().date())
    bookings = Booking.objects.filter(booking_date__date=date)
    booking_json = serializers.serialize('json', bookings)
    return HttpResponse(booking_json, content_type='application/json')

def cancel_booking(request, pk):
    if request.method == 'DELETE':
        try:
            booking = Booking.objects.get(pk=pk)
            booking.delete()
            return JsonResponse({'status': 'success'})
        except Booking.DoesNotExist:
            return JsonResponse({'status': 'error', 'message': 'Booking not found'}, status=404)
    return JsonResponse({'status': 'error', 'message': 'Invalid method'}, status=405)
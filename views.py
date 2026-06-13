from django.http import HttpResponse
from django.http import JsonResponse

def About_page(req):
    return HttpResponse("Hello World")

def Booking_page(req):
    data = {"city":"hyderabad"}
    return JsonResponse(data)
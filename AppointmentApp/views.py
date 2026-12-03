from django.http import HttpResponse

def home(request):
    return HttpResponse("Bienvenue au Cabinet Médical")
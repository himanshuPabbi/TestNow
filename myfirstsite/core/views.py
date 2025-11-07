from django.http import HttpResponse

def home(request):
    return HttpResponse("<h1>Welcome to My First Django Website!</h1>")

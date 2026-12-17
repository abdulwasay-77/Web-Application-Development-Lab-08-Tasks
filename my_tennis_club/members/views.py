from django.http import HttpResponse
from django.views import View

def members(request):
    return HttpResponse('Hello World!')

def detail(request, id):
    return HttpResponse('Member ID: ' + str(id))

def by_name(request, name):
    return HttpResponse('Looking up: ' + name)

class ClubView(View):
    def get(self, request):
        return HttpResponse('<h1>Welcome to the Club (CBV)</h1>')
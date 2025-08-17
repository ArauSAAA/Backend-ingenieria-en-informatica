from django.shortcuts import render
from datetime import datetime
import random
# from django.http import HttpResponse

# Create your views here.
def usuarios(request):
    fecha = datetime.now()
    numRandom = random.randint(1,500)
    contexto = {"fecha":fecha,
                "numRandom":numRandom}
    return render(request, 'misTemplates/info.html', contexto)
# from django.shortcuts import render
from django.http import HttpResponse
from datetime import datetime
# Create your views here.

def index(request, nombre,apellido):
    fecha = datetime.now().strftime('%m-%d-%Y')
    nombre2 = 'sebastian'
    apellido2 = 'araujo'
    html = '''
        <!DOCTYPE html>
        <html lang="en">
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <link rel="stylesheet" href="style.css">
            <title>Document</title>
        </head>
        <body>
            <h1>Bienvenido a este mundo</h1>
            <p>curso de python</p>
            <p>fecha: %s</p>
            <p>Bienvenido@ %s %s </p>
        </body>
        </html>
    '''%(fecha,nombre,apellido)
    return HttpResponse(html)

def contacto(request):
    html = '''
        <!DOCTYPE html>
            <html lang="en">
            <head>
                <meta charset="UTF-8">
                <meta name="viewport" content="width=device-width, initial-scale=1.0">
                <link rel="stylesheet" href="style.css">
                <title>Document</title>
            </head>
            <body>
                <form action="">
                    <label>nombre:</label>
                    <input type="text" name="nombre">
                    <input type="submit" value="enviar">
                    
                </form>
            </body>
            </html>
    '''
    return HttpResponse(html)


def edadFutura(request, miEdad, anioFuturo):
    fecha = datetime.now()
    fechaModificada = fecha.strftime("%Y-%m-%d")
    futuraEdad = int(miEdad) + (int(anioFuturo) - int(fecha.year))
    html = f'''
        <!DOCTYPE html>
            <html lang="en">
            <head>
                <meta charset="UTF-8">
                <meta name="viewport" content="width=device-width, initial-scale=1.0">
                <link rel="stylesheet" href="style.css">
                <title>Document</title>
            </head>
            <body>
                <h1>Edad Futura</h1>
                <p>Fecha:{fechaModificada}</p>
                <h1>Te cuento....</h1>
                <ul>
                <li>En esta fecha, en el anio {anioFuturo}, tendre {str(futuraEdad)} anios</li>
                </ul>
            </body>
            </html>
    '''
    return HttpResponse(html)
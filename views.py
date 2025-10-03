from django.shortcuts import render

def page(request, page_name='index'):
    if page_name == 'about':
        return render(request, 'templates.html', {'page': 'about'})
    return render(request, 'templates.html', {'page': 'index'})
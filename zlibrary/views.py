from django.shortcuts import render
import requests

def home(request):
    books = []
    query = ""

    if request.method == "POST":
        query = request.POST.get('query', '')
        api = f'https://www.googleapis.com/books/v1/volumes?q={query}'

        response = requests.get(api)
        if response.status_code == 200:
            books = response.json().get('items', [])

    return render(request, 'index.html', {"books": books, "query": query})


def carts(request, id):
    api = f'https://www.googleapis.com/books/v1/volumes/{id}'
    # book = {}
    response = requests.get(api)
    book = response.json()
    print(book)

    return render(request, 'carts.html', {"book": book})


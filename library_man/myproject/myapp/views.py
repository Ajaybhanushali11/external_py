from django.shortcuts import render, redirect, get_object_or_404
from .models import Author, Book

# DRF imports
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .serializers import BookSerializer

#django view (Author) plain html

def add_author(request):
    if request.method == "POST":
        name = request.POST.get('name')
        bio = request.POST.get('bio')
        birth = request.POST.get('birth')

        Author.objects.create(
            name=name,
            biography=bio,
            birthdate=birth
        )

        return redirect('author_list')

    return render(request, 'add_author.html')


def author_list(request):
    authors = Author.objects.all()
    return render(request, 'author_list.html', {'authors': authors})


def author_detail(request, pk):
    author = get_object_or_404(Author, pk=pk)
    books = Book.objects.filter(author=author)

    return render(request, 'author_detail.html', {
        'author': author,
        'books': books
    })

#api in django

@api_view(['GET', 'POST'])
def book_list_create(request):
    if request.method == 'GET':
        books = Book.objects.all()
        serializer = BookSerializer(books, many=True)
        return Response(serializer.data)

    if request.method == 'POST':
        serializer = BookSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)


@api_view(['GET', 'PUT','DELETE'])
def book_detail(request, pk):
    book = Book.objects.get(pk=pk)

    if request.method == 'GET':
        serializer = BookSerializer(book)
        return Response(serializer.data)

    if request.method == 'PUT':
        serializer = BookSerializer(book, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
    
    if request.method == 'DELETE':
        book.delete()
        return Response({"message": "Book deleted successfully"})
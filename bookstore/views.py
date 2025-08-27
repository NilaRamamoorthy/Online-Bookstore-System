

from django.shortcuts import render, get_object_or_404, redirect
from .models import Book, Author, Category
from .forms import BookForm

def book_list(request):
    books = Book.objects.all()
    return render(request, 'bookstore/book_list.html', {'books': books})

def book_detail(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    return render(request, 'bookstore/book_detail.html', {'book': book})

def author_list(request):
    authors = Author.objects.all()
    return render(request, 'bookstore/authors.html', {'authors': authors})

def author_books(request, author_id):
    author = get_object_or_404(Author, id=author_id)
    return render(request, 'bookstore/author_books.html', {'author': author})

def category_list(request):
    categories = Category.objects.all()
    return render(request, 'bookstore/categories.html', {'categories': categories})

def category_books(request, category_id):
    category = get_object_or_404(Category, id=category_id)
    return render(request, 'bookstore/category_books.html', {'category': category})

def add_book(request):
    if request.method == 'POST':
        form = BookForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('book_list')
    else:
        form = BookForm()
    return render(request, 'bookstore/add_book.html', {'form': form})

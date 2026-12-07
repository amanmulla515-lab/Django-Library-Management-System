
from datetime import date

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db.models.deletion import ProtectedError

from .models import Category, Book, Member, Loan
from .forms import CategoryForm


# Display Category List
def category_list(request):

    query = request.GET.get('search', '')

    categories = Category.objects.all().order_by('-id')

    if query:
        categories = categories.filter(name__icontains=query)

    return render(request, 'myapp/category_list.html', {
        'categories': categories,
        'search': query
    })


# Add Category
def category_add(request):

    if request.method == 'POST':

        form = CategoryForm(request.POST)

        if form.is_valid():
            form.save()

            messages.success(request, 'Category added successfully!')

            return redirect('category_list')

    else:
        form = CategoryForm()

    return render(request, 'myapp/category_form.html', {
        'form': form,
        'title': 'Add Category'
    })


# Edit Category
def category_edit(request, id):

    category = get_object_or_404(Category, id=id)

    if request.method == 'POST':

        form = CategoryForm(request.POST, instance=category)

        if form.is_valid():
            form.save()

            messages.success(request, 'Category updated successfully!')

            return redirect('category_list')

    else:
        form = CategoryForm(instance=category)

    return render(request, 'myapp/category_form.html', {
        'form': form,
        'title': 'Edit Category'
    })


# Delete Category
def category_delete(request, id):

    category = get_object_or_404(Category, id=id)

    if request.method == 'POST':

        try:
            category.delete()
            messages.success(request, 'Category deleted successfully!')

        except ProtectedError:
            messages.error(
                request,
                'Cannot delete this category because books are associated with it.'
            )

        return redirect('category_list')

    return render(request, 'myapp/category_confirm_delete.html', {
        'category': category
    })


# Dashboard
def dashboard(request):

    total_books = Book.objects.count()

    total_categories = Category.objects.count()

    total_members = Member.objects.count()

    issued_books = Loan.objects.filter(
        return_date__isnull=True
    ).count()

    overdue_books = Loan.objects.filter(
        return_date__isnull=True,
        due_date__lt=date.today()
    ).count()

    recent_books = Book.objects.order_by('-id')[:5]

    context = {
        'total_books': total_books,
        'total_categories': total_categories,
        'total_members': total_members,
        'issued_books': issued_books,
        'overdue_books': overdue_books,
        'recent_books': recent_books,
    }

    return render(request, 'myapp/dashboard.html', context)
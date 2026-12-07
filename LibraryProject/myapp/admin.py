

# Register your models here.


from django.contrib import admin
from .models import Category, Book, Member, Loan


admin.site.register(Category)
admin.site.register(Book)
admin.site.register(Member)
admin.site.register(Loan)

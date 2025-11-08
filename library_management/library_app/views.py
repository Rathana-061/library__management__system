from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from .models import Book, Member, Transaction



# Create your views here.

def home(request):
    total_books = Book.objects.count()
    available_books = Book.objects.filter(is_available=True).count()
    total_members = Member.objects.count()
    active_members = Member.objects.filter(is_active=True).count()
    
    context = {
        'total_books': total_books,
        'available_books': available_books,
        'total_members': total_members,
        'active_members': active_members,
        'user': request.user,
    }
    return render(request, 'library_app/dashboard.html', context)

# views.py
from django.shortcuts import render
from .models import Book

def book_list(request):
    search = request.GET.get('search', '')
    books = Book.objects.all()
    if search:
        books = books.filter(title__icontains=search)
    return render(request, 'library_app/book_list.html', {'books': books})



# views.py
from django.shortcuts import render, redirect
from .models import Book

def add_book(request):
    if request.method == "POST":
        title = request.POST['title']
        author = request.POST['author']
        isbn = request.POST['isbn']
        category = request.POST.get('category', '')
        is_available = request.POST.get('is_available', 'True') == 'True'
        image = request.FILES.get('images')  # must use request.FILES

        Book.objects.create(
            title=title,
            author=author,
            isbn=isbn,
            category=category,
            is_available=is_available
        )
        return redirect('book_list')
    return render(request, 'library_app/add_book.html')


def edit_book(request, pk):
    book = get_object_or_404(Book, pk=pk)
    if request.method == "POST":
        book.title = request.POST['title']
        book.author = request.POST['author']
        book.isbn = request.POST['isbn']
        book.category = request.POST.get('category', '')
        book.is_available = request.POST.get('is_available', 'True') == 'True'
        book.save()
        return redirect('book_list')
    return render(request, 'library_app/edit_book.html', {'book': book})


def delete_book(request, pk):
    book = get_object_or_404(Book, pk=pk)
    if request.method == "POST":
        book.delete()
        return redirect('book_list')
    return render(request, 'library_app/delete_book.html', {'book': book})


def book_detail(request, pk):
    book = get_object_or_404(Book, pk=pk)
    return render(request, 'library_app/book_view.html', {'book': book})

from django.shortcuts import render, get_object_or_404, redirect
from django.utils import timezone
from .models import Book, Member, Transaction



from django.contrib.auth import login
from django.contrib.auth.views import LoginView
from django.shortcuts import redirect
from django.urls import reverse_lazy
from .forms import LoginForm

class SpaceLoginView(LoginView):
    template_name = 'library_app/login.html'
    form_class = LoginForm
    redirect_authenticated_user = True
    success_url = reverse_lazy('dashboard')   # change to your home URL name

    def form_valid(self, form):
        remember_me = self.request.POST.get('remember_me')
        if not remember_me:
            # Expire when browser closes
            self.request.session.set_expiry(0)
        return super().form_valid(form)
    
    
from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.views.generic import CreateView
from django.urls import reverse_lazy
from .forms import RegisterForm

class RegisterView(CreateView):
    template_name = 'library_app/register.html'
    form_class = RegisterForm
    success_url = reverse_lazy('login')  # redirect to login after success

    def form_valid(self, form):
        user = form.save()
        login(self.request, user)  # Auto-login after successful registration
        return redirect(self.success_url)


from django.shortcuts import render, redirect, get_object_or_404
from .models import Member
from django.db.models import Q

# List Members
def member_list(request):
    search = request.GET.get('search', '')
    members = Member.objects.all()
    if search:
        members = members.filter(
            Q(name__icontains=search) |
            Q(student_id__icontains=search) |
            Q(email__icontains=search)
        )
    return render(request, 'library_app/member_list.html', {'members': members})

# Add Member
def add_member(request):
    if request.method == 'POST':
        name = request.POST['name']
        student_id = request.POST['student_id']
        email = request.POST['email']
        phone = request.POST.get('phone', '')
        is_active = request.POST['is_active'] == 'True'
        Member.objects.create(
            name=name,
            student_id=student_id,
            email=email,
            phone=phone,
            is_active=is_active
        )
        return redirect('member_list')
    return render(request, 'library_app/add_member.html')

# Edit Member
def edit_member(request, pk):
    member = get_object_or_404(Member, id=pk)
    if request.method == 'POST':
        member.name = request.POST['name']
        member.student_id = request.POST['student_id']
        member.email = request.POST['email']
        member.phone = request.POST.get('phone', '')
        member.is_active = request.POST['is_active'] == 'True'
        member.save()
        return redirect('member_list')
    return render(request, 'library_app/edit_member.html', {'member': member})

# Delete Member
def delete_member(request, pk):
    member = get_object_or_404(Member, id=pk)
    member.delete()
    return redirect('member_list')

def member_detail(request, pk):
    member = get_object_or_404(Member, id=pk)
    return render(request, 'library_app/member_view.html', {'member': member})



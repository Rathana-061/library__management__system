from django.db import models

# Create your models here.
# library_app/models.py

class Book(models.Model):
    title = models.CharField(max_length=200, null=True)
    author = models.CharField(max_length=100, null=True)
    published_date = models.DateField(null=True, blank=True)
    isbn = models.CharField(max_length=13, unique=True)
    category = models.CharField(max_length=100, null=True, blank=True)
    is_available = models.BooleanField(default=True)
    # image = models.ImageField(upload_to='book_images/', null=True, blank=True)
    def __str__(self):
        return self.title
    
    
    
class Member(models.Model):
    name = models.CharField(max_length=100)
    student_id = models.CharField(max_length=20, unique=True)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    is_active = models.BooleanField(default=True)
    date_joined = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.student_id})"


class Transaction(models.Model):
    STATUS_CHOICES = [
        ('active', 'Active'),
        ('completed', 'Completed'),
        ('overdue', 'Overdue'),
        ('pending', 'Pending'),
    ]
    
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    member = models.ForeignKey(Member, on_delete=models.CASCADE)
    borrow_date = models.DateField()
    due_date = models.DateField()
    return_date = models.DateField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='active')

    def __str__(self):
        return f"{self.member.name} - {self.book.title}"

    @property
    def is_overdue(self):
        from django.utils import timezone
        if self.status == 'active' and self.due_date < timezone.now().date():
            return True
        return False
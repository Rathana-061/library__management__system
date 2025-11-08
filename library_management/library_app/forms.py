from django import forms
from django.contrib.auth.forms import AuthenticationForm

class LoginForm(AuthenticationForm):
    username = forms.CharField(
        widget=forms.TextInput(attrs={'placeholder': 'Username', 'autocomplete': 'username', 'class': 'input-field'})
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={'placeholder': 'Password', 'autocomplete': 'current-password', 'class': 'input-field'})
    )
    
    
from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class RegisterForm(UserCreationForm):
    full_name = forms.CharField(
        max_length=100,
        widget=forms.TextInput(attrs={'placeholder': 'Full Name', 'class': 'input-field'})
    )
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={'placeholder': 'Email', 'class': 'input-field'})
    )

    class Meta:
        model = User # Use the User model
        fields = ('username', 'email', 'password1', 'password2')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Remove username field from form display, as we'll use email for it
        if 'username' in self.fields:
            self.fields['username'].widget = forms.HiddenInput()

        # Customize placeholders and remove default help text
        self.fields['password1'].widget.attrs.update({'placeholder': 'Password', 'class': 'input-field'})
        self.fields['password2'].widget.attrs.update({'placeholder': 'Confirm Password', 'class': 'input-field'})
        self.fields['password1'].help_text = None
        self.fields['password2'].help_text = None

    def save(self, commit=True):
        # Set username to be the same as the email
        self.instance.username = self.cleaned_data['email']
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        user.first_name = self.cleaned_data['full_name'].split()[0]
        user.last_name = ' '.join(self.cleaned_data['full_name'].split()[1:])
        if commit:
            user.save()
        return user

# from django import forms
# from .models import Book

# class BookForm(forms.ModelForm):
#     class Meta:
#         model = Book
#         fields = ['title', 'author', 'isbn', 'published_date', 'image']
#         widgets = {
#             # 'published_date': forms.DateInput(attrs={'type': 'date'}),
#             'image': forms.FileInput(attrs={'accept': 'images/*'}),
#             'title': forms.TextInput(attrs={'placeholder': 'Title', 'class': 'input-field'}),
#             'author': forms.TextInput(attrs={'placeholder': 'Author', 'class': 'input-field'}),
#             'isbn': forms.TextInput(attrs={'placeholder': 'ISBN', 'class': 'input-field'}),
#             'published_date': forms.DateInput(attrs={'type': 'date', 'class': 'input-field'}),
#         }
        
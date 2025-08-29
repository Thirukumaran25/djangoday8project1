from django.shortcuts import render, get_object_or_404,redirect
from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView
)
from .models import Post
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib.messages.views import SuccessMessageMixin
from django.contrib import messages
from .forms import UserRegistrationForm



# Create your views here.

def home(request):
    posts= Post.objects.all()
    return render(request, 'home.html',{'posts': posts})


class PostListView(ListView):
    model=Post
    template_name='post_list.html'
    context_object_name='posts'
    ordering =['-created_at']

class PostDetailView(DetailView):
    model=Post
    template_name='post_detail.html'

class PostCreateView(LoginRequiredMixin,SuccessMessageMixin,CreateView):
    model=Post
    template_name='post_form.html'
    fields = ['title', 'content']
    success_message='Your post has been created successfully!'

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)
    
class PostUpdateView(LoginRequiredMixin,UserPassesTestMixin,SuccessMessageMixin,UpdateView):
    model =Post
    template_name='post_form.html'
    fields=['title','content']
    success_message='Your post has been updated successfully!'

    def form_valid(self, form):
        form.instance.author =self.request.user
        return super().form_valid(form)
    
    def test_func(self):
        post = self.get_object()
        return self.request.user == post.author
    

class PostDeleteView(LoginRequiredMixin,UserPassesTestMixin,DeleteView):
    model=Post
    template_name='post_confirm_delete.html'
    success_url='/'

    def test_func(self):
        post = self.get_object()
        return self.request.user == post.author
    

def register(request):
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            username = form.cleaned_data.get('username')
            messages.success(request, f'Account created for {username}! You can now log in.')
            return redirect('login')
    else:
        form = UserRegistrationForm()
    return render(request, 'register.html', {'form': form})
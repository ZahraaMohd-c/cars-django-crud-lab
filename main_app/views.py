from django.shortcuts import render
from django.urls import reverse, reverse_lazy
from django.views.generic import ListView,DeleteView,DetailView,CreateView,UpdateView
from django.views import View
from .models import Car, Owner
from .forms import OwnerForm, CarForm
from django.contrib.auth.models import User 
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin

# Create your views here.
class OwnerList(ListView):
    model = Owner
    template_name = 'owners/owner_list.html'
    context_object_name = 'owners'

class OwnerDetails(DetailView):
    model = Owner
    template_name = 'owners/owner_details.html'
    context_object_name = 'owner'
    pk_url_kwarg = 'owner_id'


class OwnerCreate(LoginRequiredMixin,CreateView):
    model = Owner
    form_class = OwnerForm 
    template_name = 'owners/owner_form.html'
    success_url = reverse_lazy('owner_list')

class OwnerUpdate(LoginRequiredMixin,UpdateView):
    model = Owner
    form_class = OwnerForm
    template_name = 'owners/owner_form.html'
    pk_url_kwarg = 'owner_id'
    success_url = reverse_lazy('owner_list')

class OwnerDelete(DeleteView):
    model = Owner
    template_name = 'owners/owner_details.html'
    pk_url_kwarg = 'owner_id'
    success_url = reverse_lazy('owner_list')



class CarList(ListView):
    model = Car
    template_name = 'cars/car_list.html'
    context_object_name = 'cars'

class CarDetails(DetailView):
    model = Car
    template_name = 'cars/car_details.html'
    context_object_name = 'car'
    pk_url_kwarg = 'car_id'

class CarCreate(CreateView):
    model = Car
    form_class = CarForm 
    template_name = 'cars/car_form.html'
    success_url = reverse_lazy('car_list')

class CarUpdate(UpdateView):
    model = Car
    form_class = CarForm
    template_name = 'cars/car_form.html'
    pk_url_kwarg = 'car_id'
    success_url = reverse_lazy('car_list')

class CarDelete(DeleteView):
    model = Car
    template_name = 'cars/car_details.html'
    pk_url_kwarg = 'car_id'
    success_url = reverse_lazy('car_list')

class SignUpView(CreateView):
    model = User
    form_class = UserCreationForm
    success_url = reverse_lazy('login')
    template_name = 'registration/sign-up.html'


import datetime
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import render
from django.views.generic import CreateView, ListView, UpdateView, DetailView, DeleteView

from product.forms import ProductForm, ProductUpdateForm
from product.models import Product




class ProductCreateView(LoginRequiredMixin, CreateView):
    template_name = 'product/create_product.html'  
    model = Product 
    form_class = ProductForm
    success_url = '/list_product/' 

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        now = datetime.datetime.now()
        context['current_datetime'] = now

        active_product = Product.objects.all()
        context['active_product'] = active_product


        return context


class ProductListView(LoginRequiredMixin, ListView):
    template_name = 'Product/list_of_product.html'
    model = Product
    context_object_name = 'all_products' 

    def get_queryset(self):
        return Product.objects.all()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        no_of_product = Product.objects.all().count()
        context['no_of_product'] = no_of_product


        return context


class ProductUpdateView(LoginRequiredMixin, UpdateView):
    template_name = 'product/update_product.html'
    model = Product
    form_class =ProductUpdateForm
    success_url = '/list_product/'



class ProductDeleteView(LoginRequiredMixin, DeleteView):
    template_name = 'product/delete_product.html'
    model = Product
    success_url = '/list_product/'


class ProductDetailView(LoginRequiredMixin, DetailView):
    template_name = 'product/details_product.html'
    model = Product


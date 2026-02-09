from django import forms

from product.models import Product


class ProductForm(forms.ModelForm):

    class Meta:
        model = Product
        fields = '__all__'



class ProductUpdateForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['name_product', 'size','cost', 'photo_product']
        widgets = {'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Please enter your email'}), }
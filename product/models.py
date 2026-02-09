from django.db import models

choices_size =(
    ('XS','XS'),
    ('S', 'S'),
    ('M', 'M'),
    ('L','L'),
    ('XL', 'XL'),
    ('XL','XL'),
)

class Product(models.Model): 
    name_product = models.CharField(max_length=30) 
    size = models.CharField(choices=choices_size, max_length=2) 
    cost = models.DecimalField(decimal_places=2, max_digits=6)
    photo_product =models.TextField(null=True,blank=True)

    def __str__(self):
        return f'{self.name_prodact} {self.photo_product}'
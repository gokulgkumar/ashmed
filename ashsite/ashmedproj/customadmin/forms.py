from django import forms
from ashmedapp.models import Products

class ProductForm(forms.ModelForm):
    class Meta:
        model = Products
        fields = ['name', 'stock', 'price']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control','required': True}),
            'stock': forms.NumberInput(attrs={'class': 'form-control','required': True}),
            'price': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01','required': True}),
            'image': forms.ImageField(widget=forms.FileInput(attrs={'class':'form-control','accept': 'product_images/*'}))

        }
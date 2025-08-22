from django.shortcuts import render, redirect, get_object_or_404
from django.views import View
from django import forms
from .models import Product
from django.contrib import messages
from django.http import HttpResponse
from django.views.generic import TemplateView


# ==============================
#   VISTAS ESTÁTICAS
# ==============================

class HomePageView(TemplateView):
    template_name = 'pages/home.html'


class AboutPageView(TemplateView):
    template_name = 'pages/about.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update({
            "title": "About us - Online Store",
            "subtitle": "About us",
            "description": "This is an about page ...",
            "author": "Developed by: Your Name",
        })
        return context


class ContactPageView(TemplateView):
    template_name = "pages/contact.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update({
            "title": "Contact - Online Store",
            "subtitle": "Contact us",
            "description": "If you have any questions, feel free to reach out to us!",
            "phone": "+57 300 000 0000",
            "email": "support@example.com",
            "address": "Calle 123 #45-67, Bogotá, Colombia",
        })
        return context


# ==============================
#   PRODUCTOS (HARDCODEADOS + BD)
# ==============================

class ProductData:
    products = [
        {"id": "1", "name": "TV", "description": "Best TV", "price": "1200.00"},
        {"id": "2", "name": "iPhone", "description": "Best iPhone", "price": "999.99"},
        {"id": "3", "name": "Chromecast", "description": "Best Chromecast", "price": "50.00"},
        {"id": "4", "name": "Glasses", "description": "Best Glasses", "price": "20.00"},
    ]


# ==============================
#   FORMULARIO PRODUCTO
# ==============================

class ProductForm(forms.ModelForm):
    name = forms.CharField(required=True)
    price = forms.FloatField(required=True)

    class Meta:
        model = Product
        fields = ["name", "description", "price"]

    # Validación personalizada para el campo precio
    def clean_price(self):
        price = self.cleaned_data.get("price")
        if price is not None and price <= 0:
            raise forms.ValidationError("The price must be greater than zero.")
        return price


# ==============================
#   VISTAS DE PRODUCTOS
# ==============================

# Listar todos los productos
class ProductIndexView(View):
    template_name = "products/index.html"

    def get(self, request):
        default_products = ProductData.products
        db_products = Product.objects.all()

        viewData = {
            "title": "Products",
            "subtitle": "Choose a product",
            "default_products": default_products,
            "db_products": db_products,
        }
        return render(request, self.template_name, viewData)


# Mostrar detalle de un producto
class ProductShowView(View):
    template_name = "products/show.html"

    def get(self, request, id):
        # Primero busca en los predeterminados
        product = next((p for p in ProductData.products if p["id"] == id), None)

        # Si no está, busca en la base de datos
        if not product:
            product = get_object_or_404(Product, pk=id)

        viewData = {"title": "Product details", "product": product}
        return render(request, self.template_name, viewData)


# Crear producto con formulario
class ProductCreateView(View):
    template_name = "products/create.html"

    def get(self, request):
        form = ProductForm()
        viewData = {"title": "Create product", "form": form}
        return render(request, self.template_name, viewData)

    def post(self, request):
        form = ProductForm(request.POST)
        if form.is_valid():
            form.save()
            # Vista de éxito
            return render(request, "products/success.html", {
                "title": "Product created",
                "message": "Product created successfully!"
            })
        else:
            viewData = {"title": "Create product", "form": form}
            return render(request, self.template_name, viewData)

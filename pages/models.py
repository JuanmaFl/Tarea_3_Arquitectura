from django.db import models

class Product(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=255)  # actualizado a 255
    price = models.IntegerField()  # cambiado de DecimalField a IntegerField
    description = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)  # fecha creación
    updated_at = models.DateTimeField(auto_now=True)      # fecha última actualización

    def __str__(self):
        return self.name


class Comment(models.Model):

    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    description = models.TextField()
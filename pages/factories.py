import factory
from django.utils import timezone
from .models import Product

class ProductFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Product

    name = factory.Faker('company')
    price = factory.Faker('random_int', min=200, max=9000)
    description = factory.Faker('sentence', nb_words=8)
    created_at = factory.LazyFunction(timezone.now)
    updated_at = factory.LazyFunction(timezone.now)

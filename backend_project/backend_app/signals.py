from django.conf.locale import es
from django.db.models.signals import post_save,post_delete
from django.dispatch import receiver
from .models import Product
from .utils import index_product

@receiver(post_save, sender=Product)
def sync_product(sender, instance, **kwargs):
    index_product(instance)

@receiver(post_delete, sender=Product)
def delete_product(sender, instance, **kwargs):
    es.delete(
        index="products",
        id=instance.id,
        ignore=[404]
    )

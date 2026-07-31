from django.db import models


class Order(models.Model):
    customer_name = models.CharField(max_length=100)
    cake_type = models.CharField(max_length=100)
    delivery_date = models.CharField(max_length=50)
    phone = models.CharField(max_length=20)

    def __str__(self):
        return f"{self.customer_name} - {self.cake_type}"


from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

class Bike(models.Model):
        owner = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="bicycles"
    )
buyer = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="purchases"
    )
is_sold = models.BooleanField(default=False)
name = models.CharField(max_length=100)
price = models.FloatField(validators=[MinValueValidator(199.99), MaxValueValidator(6000.99)])
track = models.ImageField(upload_to='bikes/', null=True, blank=True)
brend = models.CharField(max_length=100)

    
def __str__(self):
        return self.name
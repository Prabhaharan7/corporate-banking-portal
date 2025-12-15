from django.db import models

class ForexRate(models.Model):
    pair = models.CharField(max_length=10)
    buy_rate = models.DecimalField(max_digits=12, decimal_places=4)
    sell_rate = models.DecimalField(max_digits=12, decimal_places=4)
    margin_percentage = models.DecimalField(max_digits=5, decimal_places=2, default=10.00)
    last_updated = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.pair

from django.contrib import admin
from .models import ForexRate

@admin.register(ForexRate)
class ForexRateAdmin(admin.ModelAdmin):
    list_display = ('pair', 'buy_rate', 'sell_rate', 'margin_percentage', 'last_updated')
    search_fields = ('pair',)
    list_filter = ('pair', 'last_updated')

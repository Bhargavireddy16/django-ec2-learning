from django.db import models
from apps.common.models import BaseModel
from django.conf import settings

class Item(BaseModel):
    """Sample resource model - could be products, posts, etc."""
    title = models.CharField(max_length=200, db_index=True)
    description = models.TextField(blank=True)
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='items'
    )
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    quantity = models.IntegerField(default=1)
    is_published = models.BooleanField(default=False, db_index=True)

    class Meta:
        db_table = 'items'
        verbose_name = 'Item'
        verbose_name_plural = 'Items'
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['owner', 'is_published']),
            models.Index(fields=['title', 'is_active']),
        ]

    def __str__(self):
        return self.title
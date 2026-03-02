from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse

from artworks.models import Artwork


class Order(models.Model):
    ORDER_TYPE_CHOICES = [
        ('purchase', '구매'),
        ('rental', '렌탈'),
    ]
    STATUS_CHOICES = [
        ('pending', '대기'),
        ('confirmed', '확정'),
        ('shipping', '배송중'),
        ('completed', '완료'),
        ('cancelled', '취소'),
    ]

    customer = models.ForeignKey(
        User, on_delete=models.CASCADE,
        related_name='orders', verbose_name='고객'
    )
    artwork = models.ForeignKey(
        Artwork, on_delete=models.PROTECT,
        related_name='orders', verbose_name='작품'
    )
    order_type = models.CharField('주문유형', max_length=10, choices=ORDER_TYPE_CHOICES)
    status = models.CharField('상태', max_length=15, choices=STATUS_CHOICES, default='pending')
    rental_months = models.PositiveIntegerField('렌탈 개월수', null=True, blank=True)
    total_price = models.DecimalField('총 금액', max_digits=12, decimal_places=0)
    note = models.TextField('비고', blank=True)
    created_at = models.DateTimeField('주문일', auto_now_add=True)
    updated_at = models.DateTimeField('수정일', auto_now=True)

    class Meta:
        verbose_name = '주문'
        verbose_name_plural = '주문'
        ordering = ['-created_at']

    def __str__(self):
        return f'주문#{self.pk} - {self.customer.username} - {self.artwork.title}'

    def get_absolute_url(self):
        return reverse('orders:detail', kwargs={'pk': self.pk})

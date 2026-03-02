from django.views.generic import ListView, DetailView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db import transaction

from artworks.models import Artwork
from .models import Order
from .forms import OrderCreateForm


class OrderListView(LoginRequiredMixin, ListView):
    model = Order
    template_name = 'orders/order_list.html'
    context_object_name = 'orders'
    paginate_by = 10

    def get_queryset(self):
        return (
            Order.objects
            .filter(customer=self.request.user)
            .select_related('artwork', 'artwork__artist')
        )


class OrderDetailView(LoginRequiredMixin, DetailView):
    model = Order
    template_name = 'orders/order_detail.html'
    context_object_name = 'order'

    def get_queryset(self):
        return (
            Order.objects
            .filter(customer=self.request.user)
            .select_related('artwork', 'artwork__artist')
        )


@login_required
def order_create_view(request, artwork_pk):
    """주문 생성 (FBV - transaction.atomic 사용)"""
    artwork = get_object_or_404(Artwork, pk=artwork_pk, is_available=True)

    if request.method == 'POST':
        form = OrderCreateForm(request.POST)
        if form.is_valid():
            with transaction.atomic():
                order = form.save(commit=False)
                order.customer = request.user
                order.artwork = artwork

                # 가격 계산
                if order.order_type == 'purchase':
                    order.total_price = artwork.price
                else:
                    order.total_price = artwork.rental_price * order.rental_months

                order.save()

            messages.success(request, f'주문이 접수되었습니다. (주문번호: #{order.pk})')
            return redirect('orders:detail', pk=order.pk)
    else:
        form = OrderCreateForm()

    context = {
        'form': form,
        'artwork': artwork,
    }
    return render(request, 'orders/order_form.html', context)


@login_required
def order_cancel_view(request, pk):
    """주문 취소"""
    order = get_object_or_404(Order, pk=pk, customer=request.user)

    if order.status not in ('pending', 'confirmed'):
        messages.error(request, '이 주문은 취소할 수 없는 상태입니다.')
        return redirect('orders:detail', pk=order.pk)

    if request.method == 'POST':
        order.status = 'cancelled'
        order.save()
        messages.success(request, f'주문 #{order.pk}이(가) 취소되었습니다.')
        return redirect('orders:list')

    return render(request, 'orders/order_cancel.html', {'order': order})

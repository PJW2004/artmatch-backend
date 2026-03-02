from django.contrib import admin

from .models import Order


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = (
        'id', 'customer', 'artwork_title', 'order_type',
        'status', 'total_price_display', 'created_at',
    )
    list_display_links = ('id', 'customer')
    list_filter = ('status', 'order_type', 'created_at')
    search_fields = ('customer__username', 'artwork__title', 'note')
    readonly_fields = ('created_at', 'updated_at')
    list_per_page = 20
    date_hierarchy = 'created_at'
    actions = ['mark_confirmed', 'mark_shipping', 'mark_completed', 'mark_cancelled']

    fieldsets = (
        ('주문 정보', {
            'fields': ('customer', 'artwork', 'order_type', 'rental_months'),
        }),
        ('금액 & 상태', {
            'fields': ('total_price', 'status'),
        }),
        ('비고', {
            'fields': ('note',),
        }),
        ('날짜', {
            'fields': ('created_at', 'updated_at'),
        }),
    )

    def artwork_title(self, obj):
        return obj.artwork.title
    artwork_title.short_description = '작품'

    def total_price_display(self, obj):
        return f'{obj.total_price:,.0f}원'
    total_price_display.short_description = '금액'
    total_price_display.admin_order_field = 'total_price'

    @admin.action(description='선택된 주문을 "확정" 상태로 변경')
    def mark_confirmed(self, request, queryset):
        updated = queryset.exclude(status='cancelled').update(status='confirmed')
        self.message_user(request, f'{updated}건의 주문이 확정되었습니다.')

    @admin.action(description='선택된 주문을 "배송중" 상태로 변경')
    def mark_shipping(self, request, queryset):
        updated = queryset.exclude(status='cancelled').update(status='shipping')
        self.message_user(request, f'{updated}건의 주문이 배송중으로 변경되었습니다.')

    @admin.action(description='선택된 주문을 "완료" 상태로 변경')
    def mark_completed(self, request, queryset):
        updated = queryset.exclude(status='cancelled').update(status='completed')
        self.message_user(request, f'{updated}건의 주문이 완료되었습니다.')

    @admin.action(description='선택된 주문을 "취소" 상태로 변경')
    def mark_cancelled(self, request, queryset):
        updated = queryset.update(status='cancelled')
        self.message_user(request, f'{updated}건의 주문이 취소되었습니다.')

from django.contrib import admin
from django.utils.html import format_html

from .models import Category, Artist, Artwork, SpaceType


class ArtworkInline(admin.TabularInline):
    model = Artwork
    extra = 0
    fields = ('title', 'price', 'rental_price', 'is_available', 'views_count')
    readonly_fields = ('views_count',)
    show_change_link = True


@admin.register(SpaceType)
class SpaceTypeAdmin(admin.ModelAdmin):
    list_display = ('name', 'icon', 'artwork_count', 'description')
    search_fields = ('name',)

    def artwork_count(self, obj):
        return obj.artworks.count()
    artwork_count.short_description = '작품 수'


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'artwork_count', 'description')
    search_fields = ('name',)

    def artwork_count(self, obj):
        return obj.artworks.count()
    artwork_count.short_description = '작품 수'


@admin.register(Artist)
class ArtistAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'artwork_count', 'created_at')
    search_fields = ('name', 'email')
    list_filter = ('created_at',)
    readonly_fields = ('created_at',)
    inlines = [ArtworkInline]

    def artwork_count(self, obj):
        return obj.artworks.count()
    artwork_count.short_description = '작품 수'


@admin.register(Artwork)
class ArtworkAdmin(admin.ModelAdmin):
    list_display = (
        'thumbnail_preview', 'title', 'artist', 'price_display',
        'rental_price_display', 'is_available', 'views_count', 'created_at',
    )
    list_display_links = ('title',)
    list_filter = ('is_available', 'categories', 'mood', 'color_tone', 'recommended_spaces', 'created_at')
    search_fields = ('title', 'artist__name', 'description', 'medium')
    list_editable = ('is_available',)
    filter_horizontal = ('categories', 'recommended_spaces')
    readonly_fields = ('views_count', 'created_at', 'updated_at', 'image_preview')
    list_per_page = 20

    fieldsets = (
        ('기본 정보', {
            'fields': ('title', 'artist', 'categories', 'description'),
        }),
        ('공간 매칭', {
            'fields': ('recommended_spaces', 'mood', 'color_tone'),
        }),
        ('이미지', {
            'fields': ('image', 'image_preview'),
        }),
        ('가격', {
            'fields': ('price', 'rental_price'),
        }),
        ('작품 상세', {
            'fields': ('width', 'height', 'medium', 'year_created'),
        }),
        ('상태', {
            'fields': ('is_available', 'views_count', 'created_at', 'updated_at'),
        }),
    )

    def thumbnail_preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="width:50px; height:50px; object-fit:cover; border-radius:4px;" />',
                obj.image.url,
            )
        return '-'
    thumbnail_preview.short_description = '썸네일'

    def image_preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="max-width:400px; max-height:300px;" />', obj.image.url,
            )
        return '이미지 없음'
    image_preview.short_description = '미리보기'

    def price_display(self, obj):
        return f'{obj.price:,.0f}원'
    price_display.short_description = '판매가'
    price_display.admin_order_field = 'price'

    def rental_price_display(self, obj):
        return f'{obj.rental_price:,.0f}원/월'
    rental_price_display.short_description = '렌탈가'
    rental_price_display.admin_order_field = 'rental_price'

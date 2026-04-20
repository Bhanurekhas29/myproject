from django.contrib import admin
from django.utils.html import format_html
from .models import Category, Product


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug']
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ['name']


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display  = ['product_image', 'name', 'category', 'price', 'discount_price',
                     'stock', 'is_available', 'is_featured', 'created_at']
    list_display_links = ['product_image', 'name']
    list_filter   = ['is_available', 'is_featured', 'category']
    list_editable = ['is_available', 'is_featured', 'stock']
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ['name', 'description']
    readonly_fields = ['created_at', 'updated_at', 'product_preview']
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'slug', 'category', 'description')
        }),
        ('Pricing', {
            'fields': ('price', 'discount_price')
        }),
        ('Inventory', {
            'fields': ('stock', 'is_available', 'is_featured')
        }),
        ('Image', {
            'fields': ('image', 'product_preview')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

    def product_image(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="width:50px;height:50px;object-fit:cover;border-radius:6px;" />',
                obj.image.url
            )
        return format_html('<span style="color:#aaa;">No image</span>')
    product_image.short_description = 'Image'

    def product_preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="max-width:300px;max-height:300px;border-radius:8px;" />',
                obj.image.url
            )
        return "No image uploaded yet."
    product_preview.short_description = 'Preview'

from django.contrib import admin
from .models import Reservation, MenuCategory, MenuItem,Review
from .models import GalleryCategory, GalleryItem
from .models import ContactMessage


@admin.register(Reservation)
class ReservationAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone', 'date', 'time', 'table_type', 'message', 'user', 'created_at')
    list_filter = ('table_type', 'date')
    search_fields = ('name', 'email', 'phone')


class MenuItemInline(admin.TabularInline):
    model = MenuItem
    extra = 1


@admin.register(MenuCategory)
class MenuCategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'order')
    inlines = [MenuItemInline]    
    
@admin.register(GalleryCategory)
class GalleryCategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'icon_class', 'order')
    prepopulated_fields = {'slug': ('name',)}
    ordering = ('order',)
 
 
@admin.register(GalleryItem)
class GalleryItemAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'order', 'is_active', 'created_at')
    list_filter = ('category', 'is_active')
    search_fields = ('title',)
    ordering = ('category', 'order')


admin.site.register(Review)    

admin.site.register(ContactMessage)
   
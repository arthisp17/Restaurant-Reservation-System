from django.db import models
from django.contrib.auth.models import User
from django.utils.text import slugify

class Reservation(models.Model):
    TABLE_CHOICES = [
        ('two', 'Two Person Table'),
        ('four', 'Four Person Table'),
        ('group', 'Group Table (6+ People)'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    date = models.DateField()
    time = models.TimeField()
    message = models.TextField(blank=True)
    table_type = models.CharField(max_length=10, choices=TABLE_CHOICES)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.date} ({self.get_table_type_display()})"
    

    from django.db import models
from django.contrib.auth.models import User

class MenuCategory(models.Model):
    PRICE_CHOICES = [
        ('1', '₹'),
        ('2', '₹₹'),
        ('3', '₹₹₹'),
    ]

    name = models.CharField(max_length=100)
    subhead = models.CharField(max_length=150, blank=True)
    price_range = models.CharField(max_length=1, choices=PRICE_CHOICES, default='2')
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.name


class MenuItem(models.Model):
    category = models.ForeignKey(MenuCategory, on_delete=models.CASCADE, related_name='items')
    name = models.CharField(max_length=150)
    pcs_or_serving = models.CharField(max_length=50, blank=True)  # e.g. "(6 pcs)"
    tag = models.CharField(max_length=50, blank=True)  # e.g. "(Restaurant)"
    description = models.TextField(blank=True)
    price = models.CharField(max_length=30)  # kept as CharField since you show "Rs.400 / 700"
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.name


# Keep your existing Reservation model below, unchanged
class Reservation(models.Model):
    TABLE_CHOICES = [
        ('two', 'Two Person Table'),
        ('four', 'Four Person Table'),
        ('group', 'Group Table (6+ People)'),
        ('vip', 'VIP / Private Room'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    date = models.DateField()
    time = models.TimeField()
    message = models.TextField(blank=True)
    table_type = models.CharField(max_length=10, choices=TABLE_CHOICES)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.date} ({self.get_table_type_display()})"


class GalleryCategory(models.Model):
    """
    A filterable category, e.g. Appetizers, Main Course, Desserts, Drinks, Ambiance.
    Manage these from the Django admin instead of hardcoding filter buttons.
    """
    name = models.CharField(max_length=50)
    slug = models.SlugField(max_length=60, unique=True, blank=True,
                             help_text="Auto-generated from name if left blank. Used as data-filter value.")
    icon_class = models.CharField(
        max_length=50,
        default='fas fa-th-large',
        help_text="Font Awesome icon class, e.g. 'fas fa-pepper-hot'"
    )
    order = models.PositiveIntegerField(default=0, help_text="Lower numbers appear first")
 
    class Meta:
        ordering = ['order', 'name']
        verbose_name_plural = 'Gallery Categories'
 
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)
 
    def __str__(self):
        return self.name
 
 
class GalleryItem(models.Model):
    """
    A single gallery photo. Upload the image directly in admin —
    no more manually adding filenames to a JS array.
    """
    title = models.CharField(max_length=100)
    category = models.ForeignKey(
        GalleryCategory, on_delete=models.CASCADE, related_name='items'
    )
    image = models.ImageField(upload_to='gallery/')
    order = models.PositiveIntegerField(default=0, help_text="Lower numbers appear first within a category")
    is_active = models.BooleanField(default=True, help_text="Uncheck to hide without deleting")
    created_at = models.DateTimeField(auto_now_add=True)
 
    class Meta:
        ordering = ['order', '-created_at']
 
    def __str__(self):
        return f"{self.title} ({self.category.name})"
 




class Review(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    rating = models.PositiveSmallIntegerField()
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.rating}★"
    

class ContactMessage(models.Model):
    full_name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=200, blank=True)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.full_name} - {self.subject or 'No Subject'}"    
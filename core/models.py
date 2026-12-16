from django.db import models


class ContactInquiry(models.Model):
    SERVICE_CHOICES = [
        ('english_native', 'English and Native Attire'),
        ('south_south', 'South-South Attire for Men and Ladies'),
        ('iro_buba', 'Iro (Wrapper) and Buba'),
        ('trousers_shirts', 'Custom Trousers and Shirts'),
        ('blouse_skirt', 'Tailored Blouses and Skirts'),
        ('gowns', 'Luxury Dress Gowns & Evening Couture'),
        ('alterations', 'Expert Alterations'),
        ('other', 'Other / General Enquiry'),
    ]

    name = models.CharField(max_length=120)
    email = models.EmailField()
    phone = models.CharField(max_length=40, blank=True)
    service = models.CharField(max_length=40, choices=SERVICE_CHOICES, default='other')
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Contact inquiry'
        verbose_name_plural = 'Contact inquiries'

    def __str__(self):
        return f'{self.name} — {self.get_service_display()} ({self.created_at:%d %b %Y})'

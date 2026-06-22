from django.db import models


class ProfileImage(models.Model):
    """
    Upload your profile photo from Django Admin.
    The latest active image is shown on the portfolio.
    """
    image = models.ImageField(upload_to='profile/')
    caption = models.CharField(max_length=120, blank=True, default='MD Minhajur Rahman')
    is_active = models.BooleanField(default=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Profile Image'
        verbose_name_plural = 'Profile Images'
        ordering = ['-uploaded_at']

    def __str__(self):
        return f"Profile — {self.caption} ({self.uploaded_at.strftime('%Y-%m-%d')})"

    def save(self, *args, **kwargs):
        # Deactivate all others when a new active image is saved
        if self.is_active:
            ProfileImage.objects.exclude(pk=self.pk).update(is_active=False)
        super().save(*args, **kwargs)


class Project(models.Model):
    CATEGORY_CHOICES = [
        ('data_entry', 'Data Entry & VA'),
        ('web_dev',    'Web Development'),
    ]
    title        = models.CharField(max_length=200)
    category     = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='web_dev')
    description  = models.TextField()
    skills_used  = models.CharField(max_length=300, help_text='Comma-separated: Python, Django, Excel...')
    project_url  = models.URLField(blank=True, null=True)
    is_published = models.BooleanField(default=True)
    order        = models.PositiveIntegerField(default=0)
    created_at   = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['order', '-created_at']

    def __str__(self):
        return self.title

    def skills_list(self):
        return [s.strip() for s in self.skills_used.split(',') if s.strip()]


class ContactMessage(models.Model):
    name       = models.CharField(max_length=100)
    email      = models.EmailField()
    subject    = models.CharField(max_length=200, blank=True)
    service    = models.CharField(max_length=100, blank=True)
    message    = models.TextField()
    is_read    = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"[{'Read' if self.is_read else 'New'}] {self.name} - {self.subject or self.email}"
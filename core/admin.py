from django.contrib import admin
from django.utils.html import format_html
from .models import ProfileImage, Project, ContactMessage


@admin.register(ProfileImage)
class ProfileImageAdmin(admin.ModelAdmin):
    list_display  = ('preview', 'caption', 'is_active', 'uploaded_at')
    list_filter   = ('is_active',)
    readonly_fields = ('uploaded_at', 'preview')
    ordering      = ('-uploaded_at',)

    def preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="width:60px;height:60px;border-radius:50%;object-fit:cover;" />',
                obj.image.url
            )
        return '—'
    preview.short_description = 'Photo'


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display  = ('title', 'category', 'is_published', 'order', 'created_at')
    list_filter   = ('category', 'is_published')
    list_editable = ('is_published', 'order')
    search_fields = ('title', 'description')
    ordering      = ('order',)


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display  = ('name', 'email', 'subject', 'service', 'is_read', 'created_at')
    list_filter   = ('is_read', 'service')
    list_editable = ('is_read',)
    search_fields = ('name', 'email', 'subject', 'message')
    readonly_fields = ('name', 'email', 'subject', 'service', 'message', 'created_at')
    ordering      = ('-created_at',)

    def has_add_permission(self, request):
        return False  # Messages come from the form only
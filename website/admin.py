from django.contrib import admin
from website.models import Post


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ["title", "gender", "sale", "price", "size"]
    ordering = ["size"]
    search_fields = ['title']
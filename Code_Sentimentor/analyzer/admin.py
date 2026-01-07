from django.contrib import admin
from .models import CodeSnippet

@admin.register(CodeSnippet)
class CodeSnippetAdmin(admin.ModelAdmin):
    list_display = ('id', 'created_at')
    readonly_fields = ('created_at',)
    search_fields = ('code',)
    list_filter = ('created_at',)

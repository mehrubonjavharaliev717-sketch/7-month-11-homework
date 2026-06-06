from django.contrib import admin
from django.utils.safestring import mark_safe

from .models import Movie, Actor, Country, Ganre

admin.site.site_header = "FN40"
admin.site.site_title = "fn40"


@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    list_display = ('name', 'year', 'my_test_func', 'time_check', 'get_image', 'video')
    list_display_links = ('name',)
    list_filter = ('year',)
    list_editable = ('year',)
    search_fields = ('name', 'description', 'year', 'poster')
    fieldsets = [
        (
            "Asosiy",
            {
                'fields': ['name', 'description'],
            }
        ),
        (
            "Media",
            {
                "fields": ["poster", "video"],
                "classes": ["collapse"],
                "description": "Bu yerda rasm va video bo'ladi!"
            }
        ),
        (
            "Taqdim etilgan",
            {
                "fields": ['year'],
                "classes": ["collapse"]
            }
        )
    ]
    @admin.display(description="Rasmi")
    def get_image(self, cinema):
        if cinema.poster:
            return mark_safe(f'<img src="{cinema.poster.url}" width="150px">')
        else:
            return '-'

    @admin.display(boolean=True, description="Tekin")
    def my_test_func(self, obj):
        if obj.year >= 2020:
            return False
        return True

    @admin.display(description="Vaqt bo'ldi")
    def time_check(self, obj):
        return f"{2026 - obj.year} yil bo'ldi!!!"


@admin.register(Actor)
class ActorAdmin(admin.ModelAdmin):
    pass
@admin.register(Country)
class CountryAdmin(admin.ModelAdmin):
    pass
@admin.register(Ganre)
class GanreAdmin(admin.ModelAdmin):
    pass
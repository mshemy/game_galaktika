from django.contrib import admin, messages
from django.utils.safestring import mark_safe
from .models import Game, Category


class DeveloperFilter(admin.SimpleListFilter):
    title = 'Наличие разработчика'
    parameter_name = 'dev_status'

    def lookups(self, request, model_admin):
        return [
            ('has_dev', 'Известен разработчик'),
            ('no_dev', 'Неизвестен разработчик'),
        ]

    def queryset(self, request, queryset):
        if self.value() == 'has_dev':
            return queryset.filter(developer__isnull=False)
        if self.value() == 'no_dev':
            return queryset.filter(developer__isnull=True)


@admin.register(Game)
class GameAdmin(admin.ModelAdmin):
    fields = ['title', 'slug', 'content', 'photo', 'post_photo', 'cat', 'developer', 'tags']
    #exclude = ['tags', 'is_published']
    readonly_fields = ['post_photo']
    prepopulated_fields = {"slug": ("title",)}
    filter_horizontal = ['tags']
    #filter_vertical = ['tags']
    list_display = ('title','post_photo', 'time_create', 'is_published', 'cat')
    list_display_links = ('title', )
    ordering = ['-time_create', 'title']
    list_editable = ('is_published', )
    list_per_page = 5
    actions = ['set_published', 'set_draft']
    search_fields = ['title__startswith', 'cat__name']
    list_filter = [DeveloperFilter, 'cat__name', 'is_published']
    save_on_top = True

    @admin.display(description="Изображение")
    def post_photo(self, game: Game):
        if game.photo:
            return mark_safe(f"<img src='{game.photo.url}'width = 50 > ")
        return "Без фото"

    @admin.action(description="Опубликовать выбранные записи")
    def set_published(self, request, queryset):
        count = queryset.update(is_published=Game.Status.PUBLISHED)
        self.message_user(request, f"Изменено {count} записей.")


    @admin.action(description="Снять с публикации выбранные записи")
    def set_draft(self, request, queryset):
        count = queryset.update(is_published=Game.Status.DRAFT)
        self.message_user(request, f"{count} записей снято с публикации!", messages.WARNING)


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    list_display_links = ('id', 'name')

#admin.site.register(Game, GameAdmin)

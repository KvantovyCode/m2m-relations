from django.contrib import admin
from django.core.exceptions import ValidationError
from django.forms import BaseInlineFormSet

from .models import Article, Tag, Scope


# 🔹 Валидация: только один основной тег
class ScopeInlineFormSet(BaseInlineFormSet):
    def clean(self):
        super().clean()

        main_count = 0
        for form in self.forms:
            if not form.cleaned_data or form.cleaned_data.get('DELETE'):
                continue

            if form.cleaned_data.get('is_main'):
                main_count += 1

        if main_count > 1:
            raise ValidationError(
                'Основным может быть только один раздел'
            )


# 🔹 Inline для связи Article ↔ Tag
class ScopeInline(admin.TabularInline):
    model = Scope
    formset = ScopeInlineFormSet
    extra = 1


# 🔹 Админка статьи
@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ('title', 'published_at')
    inlines = [ScopeInline]


# 🔹 Админка тегов (чтобы видеть и создавать их)
@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')



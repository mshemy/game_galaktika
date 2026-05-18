from django import template
import game.views as views
from game.models import Category, TagPost
from game.utils import menu


register = template.Library()

@register.simple_tag
def get_menu():
    return menu

@register.inclusion_tag('game/list_categories.html')
def show_categories(cat_selected=0):
    cats = Category.objects.all()
    return {"cats": cats, 'cat_selected': cat_selected}

@register.inclusion_tag('game/list_tags.html')
def show_all_tags():
    return {'tags':TagPost.objects.all()}
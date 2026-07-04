from django import template

register = template.Library()


@register.filter
def get_attr(obj, attr):
    """Get attribute or call get_FOO_display for choice fields."""
    if obj is None:
        return ''
    display = f'get_{attr}_display'
    if hasattr(obj, display):
        return getattr(obj, display)()
    value = getattr(obj, attr, '')
    if hasattr(value, 'strftime'):
        try:
            return value.strftime('%b %d, %Y')
        except Exception:
            return value
    return value


@register.filter
def edit_url(list_url_name, pk):
    """Convert list URL name to edit URL name."""
    return list_url_name.replace('_list', '_edit')


@register.filter
def delete_url(list_url_name, pk):
    return list_url_name.replace('_list', '_delete')


@register.filter
def detail_url(list_url_name):
    return list_url_name.replace('_list', '_detail')

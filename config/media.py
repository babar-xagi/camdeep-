def media_url(field) -> str | None:
    """Return a media URL, or None when the file is missing."""
    if not field:
        return None
    try:
        url = field.url
    except (ValueError, AttributeError):
        return None
    return url or None


def plain(value) -> str | None:
    """Convert Django lazy translation strings into plain JSON strings."""
    if value is None:
        return None
    return str(value)

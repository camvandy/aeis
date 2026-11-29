def select_value(settings, key, default):
    """A missing key or None inherits the default. Other values are explicit."""
    return settings.get(key) or default

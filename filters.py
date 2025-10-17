from datetime import datetime

def datetimeformat(value, format='%Y-%m-%d %H:%M'):
    if value is None:
        return ""
    if isinstance(value, int):
        # If it's a timestamp
        return datetime.fromtimestamp(value).strftime(format)
    # If it's a datetime object
    return value.strftime(format)

def init_app(app):
    app.jinja_env.filters['datetimeformat'] = datetimeformat

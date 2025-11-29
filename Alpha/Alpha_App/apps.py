from django.apps import AppConfig

class AlphaAppConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'Alpha_App'

    def ready(self):
        import Alpha_App.signals






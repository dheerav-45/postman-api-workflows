from django.apps import AppConfig


class ApiWorksConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'api_works'

    def ready(self):
        import api_works.signals

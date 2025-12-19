from django.db import models
from .utils import generate_custom_id

class BaseModel(models.Model):
    id = models.CharField(primary_key=True, max_length=32, default=generate_custom_id, editable=False)

    class Meta:
        abstract = True
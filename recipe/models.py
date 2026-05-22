from django.db import models


class Category(models.Model):
    name = models.CharField(max_length=100)

    class Meta:
        verbose_name = "Category"
        verbose_name_plural = "Categories"

    def __str__(self):
        return self.name

    def __iter__(self):
        for field in self._meta.get_fields():
            yield field.name, getattr(self, field.name, None)

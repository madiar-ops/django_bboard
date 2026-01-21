from django.core.exceptions import ValidationError
from datetime import datetime
from django.core import validators
from os.path import splitext

from django.db import models
from django.db.models import CharField


def get_timestamp_path(instance, filename):
    return f'{datetime.now().timestamp(), }{splitext(filename)[1]}'

def get_min_length():
    min_length = 4
    return min_length

def validate_even(val):
    if val % 2  != 0:
        return ValidationError('Число %(value)s нечетное',
                                code='odd',
                                params={'value': val})

class MinMaxValueValidator:
    def __init__(self, min_value, max_value):
        self.min_value = min_value
        self.max_value = max_value

    def __call__(self, val):
        if val < self.min_value or val > self.max_value:
            raise ValidationError(
                'Введенное число должно находиться в диапазоне'
                'от %(min)s до %(max)s',
                code='out_of_range',
                params={'min': self.min_value, 'max': self.max_value},
            )







class Rubric(models.Model):
    name = models.CharField(
        max_length=20,
        db_index=True,
        verbose_name='Название',
    )
    def __str__(self):
        return f'{self.name}'

    class Meta:
        verbose_name='Рубрика'
        verbose_name_plural='Рубрики'
        ordering = ('name',)

class Bb(models.Model):
    KINDS = (
        ('Купля-продажа', (
            ('b', 'Куплю'),
            ('s', 'Продам'),
         )),
        ('Обмен', (
            ('c', 'Обменяю'),
        ))
    )

    # KINDS=(
    #     (None, 'Выберите тип публикуемого обьявления'),
    #     ('b', 'Куплю'),
    #     ('s', 'Продам'),
    #     ('c', 'Обменяю'),
    # )
    kind = models.CharField(
        max_length=1,
        choices=KINDS,
        default='s',
    )


    title = models.CharField(
        max_length=50,
        verbose_name='Товар',
        validators=[validators.RegexValidator(regex=r'^.{4,}$',),
                    # validators.MinLengthValidator(get_min_length),
                    ],
        error_messages={'invalid': 'Неправильное название товара'}
    )
    content = models.TextField(
        null=True,
        blank=True,
        verbose_name='Описание',
    )
    price = models.DecimalField(
        max_digits=13,
        decimal_places=2,
        null=True,
        blank=True,
        verbose_name='Цена',
        validators=[validate_even],
    )
    published = models.DateTimeField(
        auto_now_add=True,
        db_index=True,
        verbose_name='Опубликовано',
    )

    rubric = models.ForeignKey(
    # Rubric,
        'Rubric',

        null=True,
        blank=True,
        on_delete=models.PROTECT,
        verbose_name='Рубрика',
    )

    # archive = models.FileField(upload_to=get_timestamp_path)



    def __str__(self):
            return self.title


    # def save(self, *args, **kwargs):
    #     if self.is_model_correct():
    #         super().save(*args, **kwargs)
    #
    # def delete(self,*args, **kwargs ):
    #     if self.need_to_delete():
    #         super.delete(*args, **kwargs)


    def title_and_price(self):
        if self.price:
            return f'{self.title} ({self.price})'
        return f'{self.title}'

    title_and_price.short_description = 'Название и цена'

    def clean(self):
        errors = {}
        if not self.content:
            errors['content'] = ValidationError(
                'Укажите описание продаваемого товара'
            )
        if self.price and self.price < 0:
            errors['price'] = ValidationError(
                'Укажите неотрицательное значение цены'
            )
        if errors:
            raise ValidationError(errors)

    class Meta:
        verbose_name = 'Обьявление'
        verbose_name_plural = 'Обьявления'
        ordering = ('-published',)

    class Img(models.Model):
        Img = models.ImageField(
            verbose_name='Изобржение',
            upload_to=get_timestamp_path,
        )

        desc = models.TextField(verbose_name='Описание')

        class Meta:
            verbose_name = 'Изображение'
            verbose_name_plural = 'Изображения'
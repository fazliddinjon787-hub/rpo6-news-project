from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100, verbose_name="Название категории")

    def __str__(self):
        return self.name

class Post(models.Model):
    title = models.CharField(max_length=255, verbose_name="Заголовок поста")
    content = models.TextField(verbose_name="Описание поста")
    category = models.ForeignKey(Category, on_delete=models.CASCADE, verbose_name="Категория")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата и время публикации")
    image = models.ImageField(upload_to='posts/', verbose_name="Фото (загрузить)", blank=True, null=True)
    image_url = models.URLField(verbose_name="Ссылка на фото", blank=True, null=True)

    def __str__(self):
        return self.title
    
class Adv(models.Model):
    name = models.CharField(max_length=255, verbose_name="Название компании", default="Company Name")
    image_url = models.CharField(max_length=500, verbose_name="URL фото", blank=True, null=True)
    def __str__(self):
        return self.name
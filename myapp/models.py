from django.db import models

class AITool(models.Model):
    tool_id = models.AutoField(primary_key=True)
    tool_name = models.CharField(max_length=100)
    tool_purpose = models.CharField(max_length=100)
    category = models.CharField(max_length=100, default="")
    description = models.CharField(max_length=500)
    tool_image = models.ImageField(upload_to="myapp/images", default="")
    tool_url = models.URLField(max_length=300, default="")

    def __str__(self):
        return self.tool_name

class MostPopular(models.Model):
    t_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    purpose = models.CharField(max_length=100)
    image = models.ImageField(upload_to="myapp/images", default="")
    url = models.URLField(max_length=300, default="")

    def __str__(self):
        return self.name

class Article(models.Model):
    image = models.ImageField(upload_to='myapp/images')
    name = models.CharField(max_length=100)
    para = models.TextField()
    url = models.URLField(max_length=300, default="")
    source = models.CharField(max_length=100, default="")  # New field
    def __str__(self):
        return self.name



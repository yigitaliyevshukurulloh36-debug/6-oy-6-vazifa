from django.db import models




class Company(models.Model):
    name = models.CharField(max_length=250)
    description = models.TextField()
    location = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class Building(models.Model):
    name = models.CharField(max_length=200)
    price = models.IntegerField()
    address = models.TextField()
    floors = models.IntegerField()
    image = models.ImageField(upload_to='images/', null=True, blank=True)
    company = models.ForeignKey(Company, on_delete=models.CASCADE)

    def __str__(self):
        return self.name


    def __repr__(self):
        return f'Pk {self.pk}. {self.name}'
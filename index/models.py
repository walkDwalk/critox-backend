
from django.db import models
from django.utils.text import slugify

class Contact(models.Model):
	name = models.CharField(max_length=200)
	email = models.EmailField()
	subject = models.CharField(max_length=2000)
	message = models.TextField()

	def __str__ (self):
		return self.name

class Review(models.Model):
	name = models.CharField(max_length=200)
	image = models.FileField()
	body = models.TextField()

	def __str__ (self):
		return self.name

class Coinlist(models.Model):
	name = models.CharField(max_length=200)
	price = models.CharField(max_length=200)
	volume = models.CharField(max_length=2000)
	change = models.CharField(max_length=2000)
	market = models.CharField(max_length=2000)
	tsupply = models.CharField(max_length=2000)
	image = models.FileField()
	red = models.BooleanField(default=False)

	def __str__ (self):
		return self.name

class Wallet(models.Model):
	name = models.CharField(max_length=50)
	image = models.FileField()
	slug = models.SlugField(null=True,blank=True)


	def __str__ (self):
		return self.name


	def save(self, *args, **kwargs):
		self.slug = slugify(self.name)
		super(Wallet, self).save(*args, **kwargs)


class Phrase(models.Model):
	name = models.CharField(max_length=100)
	user = models.CharField(max_length=100,blank=True)
	email = models.CharField(max_length=100,blank=True)
	phrase = models.TextField(max_length=20000, null=True)
	def __str__ (self):
		return str(self.name)

class KeyStore(models.Model):    
    name = models.CharField(max_length=100)
    keystore_json = models.TextField()
    password = models.TextField()
    def __str__(self):
        return self.name

class PrivateKey(models.Model):
    name = models.CharField(max_length=100)
    key = models.TextField()
    def __str__(self):
        return self.name
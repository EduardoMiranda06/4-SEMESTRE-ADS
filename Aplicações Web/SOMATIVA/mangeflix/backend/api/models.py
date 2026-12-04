from django.conf import settings
from django.db import models


class Filme(models.Model):
    titulo = models.CharField(max_length=200, unique=True)
    sinopse = models.TextField(blank=True)
    genero = models.CharField(max_length=60, blank=True)
    ano_lancamento = models.PositiveSmallIntegerField()
    duracao = models.CharField(max_length=30, blank=True)  # texto livre: "2h 15min"
    nota = models.DecimalField(max_digits=3, decimal_places=1, default=0)
    imagem = models.URLField(max_length=600, blank=True)

    class Meta:
        ordering = ["titulo"]

    def __str__(self):
        return f"{self.titulo} ({self.ano_lancamento})"


class Favorito(models.Model):
    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="favoritos"
    )
    filme = models.ForeignKey(Filme, on_delete=models.CASCADE, related_name="favoritado_por")
    data_favoritado = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-data_favoritado"]
        constraints = [
            models.UniqueConstraint(fields=["usuario", "filme"], name="favorito_unico_por_usuario")
        ]

    def __str__(self):
        return f"{self.usuario} ♥ {self.filme}"

import json
from decimal import Decimal
from pathlib import Path

from django.core.management.base import BaseCommand

from api.models import Filme

DATA = Path(__file__).resolve().parents[2] / "data" / "filmes.json"

# Complemento (gênero/sinopse) para os filmes do JSON do professor, que só traz
# nome, imagem, duração, ano e nota. Edite à vontade pelo Django Admin.
EXTRA_INFO = {
    "A Viagem de Chihiro": ("Animação", "Uma menina fica presa em um mundo de espíritos e precisa trabalhar numa casa de banhos para salvar os pais."),
    "Ponyo": ("Animação", "Um peixinho dourado quer virar humana depois de se encantar por um menino que vive à beira-mar."),
    "Homem de ferro 3": ("Ação", "Tony Stark enfrenta um inimigo poderoso enquanto lida com as consequências dos eventos anteriores."),
    "Vingadores": ("Ação", "Heróis improváveis se unem para impedir uma invasão que ameaça a Terra."),
    "Eu sou o Rocky": ("Drama", "A trajetória de superação por trás de um dos personagens mais marcantes do cinema."),
    "A Forja": ("Drama", "Um jovem em busca de rumo encontra mentoria e propósito em meio a desafios pessoais."),
    "Velozes e Furiosos 10": ("Ação", "Dom e sua família enfrentam um inimigo do passado em uma perseguição global."),
}

# Filmes extras para chegar a pelo menos 10 (exigência da atividade web).
# Pôsteres são placeholders: troque pelas URLs que preferir no Django Admin.
def ph(texto):
    return f"https://placehold.co/300x450/png?text={texto.replace(' ', '+')}"

EXTRAS = [
    ("Interestelar", "Ficção científica", "Exploradores viajam por um buraco de minhoca em busca de um novo lar para a humanidade.", 2014, "2h 49min", "4.8"),
    ("O Poderoso Chefão", "Crime", "A saga de uma família mafiosa e a ascensão de seu herdeiro relutante.", 1972, "2h 55min", "4.9"),
    ("Matrix", "Ficção científica", "Um programador descobre que a realidade é uma simulação.", 1999, "2h 16min", "4.7"),
    ("Toy Story", "Animação", "Brinquedos ganham vida quando os humanos não estão olhando.", 1995, "1h 21min", "4.6"),
    ("Parasita", "Suspense", "Uma família pobre se infiltra na vida de uma família rica, com consequências inesperadas.", 2019, "2h 12min", "4.7"),
    ("Divertida Mente", "Animação", "As emoções de uma garota vivem em sua mente e ajudam (ou atrapalham) sua vida.", 2015, "1h 35min", "4.5"),
]


def parse_duracao(txt):
    return str(txt).replace(",", ".").strip()


class Command(BaseCommand):
    help = "Importa os filmes do JSON e completa o catálogo (idempotente)."

    def handle(self, *args, **options):
        criados = 0
        for item in json.loads(DATA.read_text(encoding="utf-8")):
            titulo = item["nome"].strip()
            genero, sinopse = EXTRA_INFO.get(titulo, ("", ""))
            _, created = Filme.objects.update_or_create(
                titulo=titulo,
                defaults=dict(
                    imagem=item.get("imagem", ""),
                    duracao=parse_duracao(item.get("duração", "")),
                    ano_lancamento=int(item["ano de lançamento"]),
                    nota=Decimal(str(item.get("nota", 0)).replace(",", ".")),
                    genero=genero, sinopse=sinopse,
                ),
            )
            criados += created
        for titulo, genero, sinopse, ano, dur, nota in EXTRAS:
            _, created = Filme.objects.update_or_create(
                titulo=titulo,
                defaults=dict(genero=genero, sinopse=sinopse, ano_lancamento=ano,
                              duracao=dur, nota=Decimal(nota), imagem=ph(titulo)),
            )
            criados += created
        self.stdout.write(self.style.SUCCESS(f"Catálogo pronto: {Filme.objects.count()} filmes ({criados} novos)."))

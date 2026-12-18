"""Official link directory; entries are pointers, not verified live integrations."""
from .sources import SOURCES, ESSE3

SERVICES = [
    {"topic": key, "title": s.title, "url": s.url, "description": s.description, "mode": "public_page"}
    for key, s in SOURCES.items()
] + [
    {"topic": "esse3", "title": "Esse3 – area studenti", "url": ESSE3, "description": "Libretto, tasse, appelli e prenotazioni nel portale.", "mode": "manual"},
    {"topic": "agendaweb", "title": "Agenda Web", "url": "https://unica.easystaff.it/AgendaWeb/", "description": "Orari di lezioni ed esami; ricerca nell'interfaccia ufficiale.", "mode": "manual"},
    {"topic": "calendario", "title": "Calendario accademico", "url": "https://www.unica.it/it/didattica/studiare/calendario-accademico-e-didattico", "description": "Scadenze e periodi didattici.", "mode": "manual"},
    {"topic": "corsi", "title": "Catalogo corsi", "url": "https://unica.coursecatalogue.cineca.it/", "description": "Corsi e insegnamenti.", "mode": "manual"},
    {"topic": "tirocini", "title": "Tirocini", "url": "https://www.unica.it/it/didattica/studiare/tirocini", "description": "Informazioni sui tirocini.", "mode": "manual"},
    {"topic": "opac", "title": "Catalogo bibliotecario", "url": "https://opac.regione.sardegna.it/SebinaOpac", "description": "Ricerca libri e risorse; prestiti nel portale.", "mode": "manual"},
    {"topic": "ingambiente", "title": "Ingegneria per l'ambiente e il territorio", "url": "https://web.unica.it/unica/it/crs_ingambiente_s04_ss02.page", "description": "Pagina storica del corso; verificare anno e ordinamento.", "mode": "manual"},
]

def find_services(query=""):
    words = query.casefold().split()
    return [s.copy() for s in SERVICES if all(word in " ".join(s.values()).casefold() for word in words)]

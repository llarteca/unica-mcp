"""Fixed public sources; no login, cookies, or arbitrary URL fetching."""
from dataclasses import dataclass

@dataclass(frozen=True)
class Source:
    title: str
    url: str
    description: str

SOURCES = {
    "esami": Source("Esami", "https://www.unica.it/it/didattica/studiare/esami", "Regole, appelli e procedura di prenotazione."),
    "lezioni": Source("Lezioni", "https://www.unica.it/it/didattica/studiare/lezioni", "Calendario, Agenda web e UniCa Easy."),
    "erasmus": Source("Erasmus+ Studio", "https://www.unica.it/it/internazionale/studiare-allestero/erasmus-studio", "Mobilità e collegamenti ai bandi."),
    "collaborazioni": Source("Collaborazioni studentesche", "https://www.unica.it/it/didattica/diritto-allo-studio/collaborazioni-studentesche", "Bandi per attività a tempo parziale."),
    "biblioteche": Source("Sistema Bibliotecario", "https://web.unica.it/unica/it/sba.page", "Risorse, cataloghi e servizi."),
}
ESSE3 = "https://unica.esse3.cineca.it/Home.do"

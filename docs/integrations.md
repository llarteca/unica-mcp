# Integrazioni: ricognizione e scelte

| Progetto | Informazioni esaminate | Scelta |
| --- | --- | --- |
| [Esse3Api](https://github.com/LorenzoLeonardini/Esse3Api) ([PyPI 1.2](https://pypi.org/project/Esse3Api/)) | Client storico MIT, README menziona Cagliari; repository archiviato. | Schema storico offline; nessuna autenticazione o chiamata privata. |
| [uniApi-Esse3](https://github.com/UniversitaDellaCalabria/uniApi-Esse3) | Wrapper universitario per accessi e dati Esse3. | Riferimento architetturale, non riuso di codice o credenziali. |
| [UniVerso-Parthenope](https://github.com/SalvatoreDiPalo/UniVerso-Parthenope) | App che dichiara appelli, prenotazioni, voti e orari; GPL-3.0. | Riferimento di funzionalità, nessun codice GPL copiato nella base MIT. |
| [universita_app](https://github.com/cristianobattini/universita_app) | Architettura a connettori per atenei. | Separazione trasporto, catalogo, normalizzazione dati. Nessun codice copiato. |

Il codice di questa versione è originale; le compatibilità dichiarate dagli altri progetti non dimostrano accesso attuale a UniCa.

## Fonti e limiti

- [SDK MCP Python](https://github.com/modelcontextprotocol/python-sdk)
- [Cineca – servizi REST e abilitazioni](https://eventi.cineca.it/it/node/2218).
- [Lezioni UniCa](https://www.unica.it/it/didattica/studiare/lezioni) e [Agenda Web](https://unica.easystaff.it/AgendaWeb/).
- [EasyStaff AgendaWeb](https://www.easystaff.it/easystaff/cms/soluzioni/easy-academy/agendaweb.html): il fornitore descrive l'esportazione su dispositivi; modalità e file UniCa non collaudati.
- [Note legali UniCa](https://www.unica.it/eng/node/1068). Nessuna copia di dataset di ateneo nel repository.

Il tentativo di accesso pubblico al tabellone Esse3 ha restituito HTTP 403 nell'ambiente di sviluppo. Le regole robots osservate di AgendaWeb limitano l'accesso automatizzato: non tentare di aggirarle. Usare portali ufficiali manualmente e interfacce esplicitamente autorizzate.

Per una vera integrazione live servono documentazione, autorizzazione, ambiente di prova e regole di trattamento dati. Il prossimo passaggio è chiedere collaborazione al SID UniCa (direzione.sid@unica.it) e per Agenda Web (agendaweb@unica.it). Nessuna richiesta è stata inviata.

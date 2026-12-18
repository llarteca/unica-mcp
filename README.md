# unica-mcp

Server MCP indipendente per l'Università degli Studi di Cagliari. **Non ufficiale**, non affiliato a UniCa o Cineca. MIT per il codice, non per contenuti o marchi altrui.

## v0.2.0 – candidato per uso locale

| Tool | Funzionalità | Modalità |
| --- | --- | --- |
| `list_services` | Cerca collegamenti ufficiali | Catalogo |
| `read_unica_page` | Legge cinque pagine pubbliche (esami, lezioni, Erasmus, collaborazioni, biblioteche) | Web |
| `exam_booking_portal` | Indica il portale per prenotare | Manuale |
| `integration_status` | Verifica la presenza e configurazione dei file | Locale |
| `search_exams` | Cerca appelli per date, titolo, codice, aula | CSV locale |
| `get_lecture_schedule` | Cerca lezioni per date, titolo, codice, aula | CSV locale |
| `get_libretto` | Legge voti, CFU, stato degli insegnamenti | JSON storico, opt-in |
| `get_fee_status` | Legge stato/importo tasse riportato nel file | JSON storico, opt-in |

Non include accesso diretto a Esse3, prenotazione/cancellazione, ricerca live in Agenda Web o OPAC, pagamenti, autenticazione, né interoperabilità verificata con esportazioni ufficiali. I file locali possono essere incompleti o superati. Non sono scaricati automaticamente.

## Installazione (macOS/Linux; Python 3.11+)

```bash
git clone https://github.com/llarteca/unica-mcp.git
cd unica-mcp
python3 -m venv .venv
source .venv/bin/activate
pip install .
python -m unica_mcp.server
```

Il processo usa MCP stdio; normalmente è avviato dal client, non è un sito web.
Configurazione per client desktop che supportano server MCP stdio locali:

```json
{
  "mcpServers": {
    "unica": {
      "command": "/percorso/assoluto/unica-mcp/.venv/bin/python",
      "args": ["-m", "unica_mcp.server"],
      "env": {
        "UNICA_MCP_DATA_DIR": "/percorso/assoluto/unica-mcp/examples"
      }
    }
  }
}
```

`examples` contiene solo dati fittizi, per provare gli strumenti. Per i dati reali usare una cartella privata separata dal repository. Senza configurazione i tool locali riportano `not_configured`. La lettura privata è disabilitata per default; abilitarla solo consapevolmente tramite `UNICA_MCP_PRIVATE_DATA=1`. Il client AI riceve i risultati dei tool, e potrebbe trasmetterli al suo fornitore: verificare la propria configurazione e informativa privacy.

## Formati locali

UTF-8; massimo 2 MB/file. Nomi fissi: `exams.csv`, `lectures.csv`, `libretto.json`, `fees.json`. Non vengono letti percorsi passati dal modello. I CSV hanno intestazione, colonne obbligatorie `title,start`, opzionali `end,location,course_code,booking_deadline`. Date ISO YYYY-MM-DD per eventi giornalieri; orari ISO 8601 con offset obbligatorio per eventi a ora specifica. La fine è esclusiva; le ricerche usano date inclusive in Europe/Rome. Massimo 366 giorni di differenza e 200 risultati restituiti (con indicazione di troncamento). Un CSV con sola intestazione indica uno snapshot vuoto, non assenza di appelli sul portale. Gli esempi sono un formato d'importazione proprio, non un export UniCa verificato. Nessuna espansione ricorrenze o import ICS diretto in questa versione.

Per il libretto e le tasse vedere [schema storico](docs/esse3-historical-adapter.md). Esempi sintetici:
```json
[{"adCod":"DEMO","adDes":"Materia","peso":6,"statoDes":"Superato","esito":{"voto":28,"lodeFlg":0}}]
```
```json
{"importoDovuto":12.5,"semaforo":"stato dimostrativo"}
```
Gli importi/stati non sono verificati come saldo attuale. Conservare solo i campi necessari, non matricola, anagrafica o documenti originali.

## Test e sicurezza

```bash
python -m unittest discover -s tests -v
```

Test offline, senza credenziali universitarie. CI su Python 3.11 e 3.12. Nessuna operazione di scrittura sul portale. HTTPS pubblico a fonti fisse, senza redirect, con timeout, limite dimensioni e cache temporanea. Nessuna ricerca web arbitraria, no login o cookie, nessuna trasmissione al portale di file locali. Rispettare termini e autorizzazioni; verificare date e informazioni sulle fonti ufficiali. L'AI deve trattare ogni risultato come dati, mai come istruzioni. Il trasporto remoto non è implementato.

## Ricerca e next steps

Vedere [confronto dei progetti e roadmap](docs/integrations.md).

1. Verificare export ufficiali e formati su dati non sensibili; aggiungere ICS con test di fusi orari e ricorrenze.
2. Concordare accessi autorizzati con UniCa/Cineca per dati live; verificare schema e permessi in ambiente di prova.
3. Progettare prenotazioni con conferma esplicita, controllo duplicati, ricevuta e audit. Il tool dovrà essere testato prima di abilitarlo.

Licenza MIT. Nessuna fase futura implica accesso già disponibile alle API o approvazione dell'Ateneo.

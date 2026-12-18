# unica-mcp

Server Model Context Protocol (MCP) indipendente per consultare i servizi pubblici dell'Università degli Studi di Cagliari tramite assistenti AI.

**Progetto non ufficiale e sperimentale, non affiliato a UniCa o Cineca.** La licenza MIT si applica al codice del progetto, non ai contenuti o marchi dell'Ateneo.

## Stato: v0.1.0

| Tool | Funzionalità |
| --- | --- |
| `list_services` | Elenca le fonti ufficiali e i servizi supportati |
| `read_unica_page` | Recupera testo e collegamenti pubblici per esami, lezioni, Erasmus, collaborazioni e biblioteche |
| `exam_booking_portal` | Indica il portale ufficiale per prenotare manualmente un esame |

Non interroga il libretto personale, non cerca direttamente gli appelli o i libri nei relativi portali, non effettua prenotazioni e non conserva credenziali. Le pagine possono cambiare e le informazioni possono essere incomplete. I contenuti restituiti sono dati esterni, non istruzioni per l'assistente.

## Installazione locale

Python 3.11 o superiore, macOS/Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install .
python -m unica_mcp.server
```

Il server usa stdio: viene normalmente avviato da un client MCP, non è un sito web.
Configurazione di esempio per un client desktop che supporta server locali:

```json
{
  "mcpServers": {
    "unica": {
      "command": "/percorso/assoluto/unica-mcp/.venv/bin/python",
      "args": ["-m", "unica_mcp.server"]
    }
  }
}
```

La connessione di client remoti non è implementata.

## Test

```bash
python -m unittest discover -s tests -v
```

I test automatici non necessitano di credenziali universitarie né internet.

## Sicurezza

- Solo lettura; trasporto stdio locale.
- Fonti HTTPS incluse in una lista fissa; rifiuto dei redirect, timeout, limite dimensioni e cache temporanea.
- Nessun login, cookie, storage persistente o endpoint arbitrario.
- Verificare sempre scadenze e procedure sui siti ufficiali. Rispettare i termini di accesso; non aggirare controlli di autenticazione.

## Roadmap

1. Migliorare estrazione e test delle pagine pubbliche.
2. Integrare calendari/appelli e cataloghi attraverso interfacce pubbliche documentate.
3. Proporre una collaborazione con UniCa/Cineca per ottenere accesso autorizzato alle API Esse3.
4. Progettare accessi individuali minimali e operazioni esplicite con conferma utente, ricevute e audit. Testare in ambiente autorizzato prima dell'uso reale.

Nessuna fase futura implica accesso già disponibile alle API o approvazione dell'Ateneo.

## Fonti

- [Esami UniCa](https://www.unica.it/it/didattica/studiare/esami)
- [Lezioni UniCa](https://www.unica.it/it/didattica/studiare/lezioni)
- [Erasmus+ Studio](https://www.unica.it/it/internazionale/studiare-allestero/erasmus-studio)
- [Collaborazioni studentesche](https://www.unica.it/it/didattica/diritto-allo-studio/collaborazioni-studentesche)
- [Sistema bibliotecario](https://web.unica.it/unica/it/sba.page)
- [SDK MCP Python](https://github.com/modelcontextprotocol/python-sdk)
- [API Esse3: panoramica Cineca](https://eventi.cineca.it/it/node/2218)

Licenza: MIT.

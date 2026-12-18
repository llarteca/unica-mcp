# Esse3 historical interoperability spike (18 December 2026)

Historical research retained for v0.2.0. The adapter now feeds opt-in local MCP tools only; it does not connect to Esse3 or request credentials.

## Research

- Upstream: https://github.com/LorenzoLeonardini/Esse3Api (MIT, archived on 2024-01-21).
- Source release examined: https://pypi.org/project/Esse3Api/ (1.2, 2020-07-17). Verified archive SHA-256: d65c957716142d8c1429a8cfd68cb25b386dbd1587a46f309d12db6042e87599.
- Upstream README reports a successful historical test for Cagliari; neither present availability nor permission to use the API is established.
- The package implements a student session using username/password HTTP Basic authentication and reads career, personal data, gradebook, fee status and profile photo. No exam availability search or booking method in the examined release. Do not equate historical gradebook entries with upcoming bookable appelli.
- Issues found: no explicit request timeout, incomplete handling of error responses, direct handling of passwords and sensitive identifiers, implicit response schema assumptions. Do not install or run the historical client with real credentials.
- Cineca explains technical account provisioning and access permissions: https://eventi.cineca.it/it/node/2218.

## Offline adapter

Original implementation of pure data normalization based on documented historical field names observed in the source release; no third-party source code copied. Supports gradebook and fee status fixtures only; does not normalize or export names, fiscal codes, matricola or profile photos. Unknown values remain unknown; malformed values fail closed. No personal data in tests.

Run:
```bash
python -m unittest discover -s tests -v
```

## Next gate

Obtain authorized API documentation and a test environment or a sanctioned data export. Confirm versions, scoped user authorization, status/grade conventions, date format, currencies, and response schemas before a live transport. Appelli and bookings need separate documented interfaces; do not infer them from the gradebook. No authentication bypass or undocumented endpoint probing.

Potential limitations: this prototype recognizes only simple numeric, string and date formats in synthetic examples and might need revision for real payloads. Fee status is not a verified balance. The local MCP tools report their snapshot provenance and are disabled for private data by default.

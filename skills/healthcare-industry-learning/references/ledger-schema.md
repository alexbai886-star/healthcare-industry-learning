# Evidence ledger JSON contract

Use a JSON object with `mode` ("live" or "synthetic"), `window_start`, `window_end` and `retrieved_on` (ISO 8601 YYYY-MM-DD), `timezone` (IANA name or UTC), `coverage` (object), `limitations` (string, required if fewer than 5 verified events), and `events` (array). Coverage keys: policy, life_sciences, medtech, delivery, capital; each is a string describing search effort/gaps. Use an event record:
- event_id (unique stable slug; same underlying event gets the same ID), headline, event_date, publication_date (both ISO dates; use event date for first public disclosure), region, category (coverage key), layer (L01–L08), evidence_status (verified_primary, attributed_company, corroborated_secondary; watchlist stays separate).
- facts, analysis, stakeholders, trend, counter_signal, concept, caveat (nonempty strings).
- sources (array of objects): issuer, title, url (full direct HTTP(S) link), published_on, accessed_on, source_class ("P", "C", "S"), claim_scope, independence_group (same underlying origin = same group).
- optional watchlist (array; clearly excluded from the verified count), concept_updates (array), trend_updates (array).

Record sources by actual publishing and access date, which may differ from event date. Older sources can be included for contextual corroboration if the new disclosure itself is within the window. The validator checks structural completeness and source-tier support only; it cannot verify URLs, source independence, accuracy or duplicates with different IDs. A synthetic ledger is for offline tests and never publishable as news.

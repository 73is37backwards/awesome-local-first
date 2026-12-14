# Awesome Local-First

**English** · [Русский](README.ru.md)

[![Catalogue validation](https://github.com/Onmaynec/awesome-local-first/actions/workflows/validate.yml/badge.svg)](https://github.com/Onmaynec/awesome-local-first/actions/workflows/validate.yml)
[![License: CC0](https://img.shields.io/badge/license-CC0--1.0-lightgrey.svg)](LICENSE)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

A curated list of tools and resources for local-first and offline-first software.

Data should remain useful on the device even without a connection. Sync is not a prerequisite for getting work done. This list puts the practical differences next to the links: conflict handling, sync, licensing and maintenance.

**82 entries · 9 categories.**

## How to suggest a project

1. Pick a [good first issue](https://github.com/Onmaynec/awesome-local-first/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22) or suggest a project of your own. Include a link and explain what works offline and what, if anything, sync is needed for.
2. To submit a PR, add a bilingual entry to `data/entries.json`, link to an upstream source, and regenerate both READMEs with `python scripts/render.py`. [Example: adding Orkas](https://github.com/Onmaynec/awesome-local-first/pull/3).

## Contents

- [CRDT libraries](#crdt-libraries) (8)
- [Sync engines (DB-level)](#sync-engines) (8)
- [Full-stack frameworks](#full-stack-frameworks) (8)
- [Local databases](#local-databases) (10)
- [P2P & networking](#p2p-networking) (11)
- [Storage & persistence](#storage-persistence) (12)
- [Applications](#applications) (15)
- [Developer tools](#developer-tools) (9)
- [Resources](#resources) (1)
- [Engine comparison](docs/comparison.md)
- [Contributing](CONTRIBUTING.md)
- [Roadmap](ROADMAP.md)

## Legend

**CRDT:** yes — built in; no — not built in; optional — integration; unknown — not confirmed; n/a — not applicable.

**Sync:** the replication model, not a guarantee of full offline operation. Licenses refer to the linked component; hosted products may have separate terms.

**Status:** active — recent activity; beta — experimental; stale — no push for over 365 days; archived — retired; dead — link returned 404/410. These are signals, not quality ratings.

See [the JSON catalogue](data/entries.json) for metadata sources. Unknown values stay unknown.

<a id="crdt-libraries"></a>

## CRDT libraries

| Name | Description | CRDT | Sync | License | Status |
| --- | --- | --- | --- | --- | --- |
| [Automerge](https://github.com/automerge/automerge) | JSON-like collaborative documents with automatic merging. | yes | Transport separate | MIT | active |
| [Collabs](https://github.com/composablesys/collabs) | Composable collaborative data structures for TypeScript. | yes | Custom network | Apache-2.0 | stale |
| [Diamond Types](https://github.com/josephg/diamond-types) | Experimental Rust CRDT for collaborative text. | yes | Transport separate | ISC | beta |
| [json-joy](https://github.com/streamich/json-joy) | JSON CRDT implementation and editing utilities. | yes | Transport separate | Apache-2.0 (package) | active |
| [Loro](https://github.com/loro-dev/loro) | CRDTs for collaborative JSON, text and version history. | yes | Transport separate | MIT | active |
| [Rust CRDT](https://github.com/rust-crdt/rust-crdt) | Serializable Rust CRDT primitives (sets, registers, counters). | yes | Transport separate | Apache-2.0 | stale |
| [Yjs](https://github.com/yjs/yjs) | Shared types for text, arrays and maps; lots of editor bindings. | yes | Providers / P2P | MIT | active |
| [Yrs](https://github.com/y-crdt/y-crdt) | Rust implementation of Yjs, with bindings for other languages. | yes | Providers / custom | MIT | active |

<a id="sync-engines"></a>

## Sync engines (DB-level)

| Name | Description | CRDT | Sync | License | Status |
| --- | --- | --- | --- | --- | --- |
| [Apache CouchDB](https://github.com/apache/couchdb) | JSON document database with multi-primary replication. | no | HTTP replication | Apache-2.0 | active |
| [Couchbase Sync Gateway](https://github.com/couchbase/sync_gateway) | Synchronization and access control for Couchbase Lite clients. | no | Client/server | Mixed incl. BUSL-1.1 | active |
| [cr-sqlite](https://github.com/vlcn-io/cr-sqlite) | Extends SQLite with convergent multi-writer tables. | yes | Transport separate | MIT | active |
| [Electric](https://github.com/neondatabase/electric) | Streams subsets of Postgres data into clients; read-path only. | no | Server → client (HTTP) | Apache-2.0 | active |
| [PowerSync](https://github.com/powersync-ja/powersync-service) | Backend-to-SQLite sync with a client upload queue. | no | Server + client uploads | Apache-2.0 (service) | active |
| [RxDB](https://github.com/pubkey/rxdb) | Reactive client database with adaptable push/pull replication. | optional | Custom backend / plugins | Apache-2.0 (core) | active |
| [Triplit](https://github.com/aspen-cloud/triplit) | Full-stack database with subscriptions and field-level merging. | yes | WebSocket client/server | AGPL-3.0 | active |
| [Zero](https://github.com/rocicorp/mono) | Reactive queries and server reconciliation; offline reads only after disconnect. | no | Server reconciliation | Apache-2.0 (repo) | active |

<a id="full-stack-frameworks"></a>

## Full-stack frameworks

| Name | Description | CRDT | Sync | License | Status |
| --- | --- | --- | --- | --- | --- |
| [DXOS](https://github.com/dxos/dxos) | Decentralized app SDK with ECHO graph storage and collaboration. | yes | P2P / WebRTC | FSL-1.1-Apache-2.0 | active |
| [Evolu](https://github.com/evoluhq/evolu) | SQLite data layer with encrypted change replication and self-hostable relays. | yes | Encrypted relays | MIT | active |
| [GUN](https://github.com/amark/gun) | Decentralized graph data with offline persistence and modular identity/security tools. | yes | P2P / relay peers | Zlib OR MIT OR Apache-2.0 | active |
| [Instant](https://github.com/instantdb/instant) | Relational queries, offline caching, optimistic mutations, auth and presence. | unknown | Client/server | Apache-2.0 | active |
| [Jazz](https://github.com/garden-co/jazz) | Relational data layer with an opt-in offline client and declarative permissions (2.0 beta). | unknown | Server reconciliation | MIT | beta |
| [LiveStore](https://github.com/livestorejs/livestore) | Reactive SQLite state built from a synchronized event log. | no | Event log / provider | Apache-2.0 | beta |
| [NextGraph](https://github.com/nextgraph-org/nextgraph-rs) | Encrypted P2P framework for RDF, rich text and structured documents; GitHub mirror. | yes | P2P / brokers | MIT OR Apache-2.0 | beta |
| [Verdant](https://github.com/a-type/verdant) | IndexedDB-backed, typed documents with an optional sync server and presence. | yes | HTTP / WebSocket | MIT | beta |

<a id="local-databases"></a>

## Local databases

| Name | Description | CRDT | Sync | License | Status |
| --- | --- | --- | --- | --- | --- |
| [Apache PouchDB](https://github.com/apache/pouchdb) | Browser-friendly document database implementing CouchDB replication. | no | CouchDB replication | Apache-2.0 | active |
| [Dexie.js](https://github.com/dexie/Dexie.js) | IndexedDB wrapper with live queries and optional Dexie Cloud synchronization. | no | Optional Dexie Cloud | Apache-2.0 (library) | active |
| [Fireproof](https://github.com/fireproof-storage/fireproof) | Embedded document ledger with Merkle CRDTs and encrypted content-addressed sync. | yes | Storage gateways | Apache-2.0 | active |
| [ForgeDB](https://github.com/Onmaynec/ForgeDB) | Embedded Rust key-value store with transactions, write-ahead logging and crash recovery. | no | No built-in sync | MIT | active |
| [OrbitDB](https://github.com/orbitdb/orbitdb) | Peer-replicated event logs, documents and key-value stores on Merkle-CRDTs. | yes | IPFS / libp2p | MIT | active |
| [PGlite](https://github.com/electric-sql/pglite) | PostgreSQL compiled to WebAssembly, with optional durable storage and live queries. | no | Optional Electric read sync | Apache-2.0 (wrapper) | beta |
| [Realm JS (community)](https://github.com/realm/realm-js/tree/community) | On-device object database for JS/TS; community build excludes deprecated Atlas Device Sync. | no | None in community build | Apache-2.0 | active |
| [SQLite](https://sqlite.org/) | Embedded SQL engine and application file format; no built-in runtime replication. | no | None; application-defined | Public domain | active |
| [TinyBase](https://github.com/tinyplex/tinybase) | Reactive key-value/table store with MergeableStore CRDT and persistence adapters. | yes | Synchronizers / adapters | MIT | active |
| [WatermelonDB](https://github.com/Nozbe/WatermelonDB) | Reactive SQLite-oriented database for React and React Native; bring your own sync backend. | no | Push/pull API | MIT | active |

<a id="p2p-networking"></a>

## P2P & networking

| Name | Description | CRDT | Sync | License | Status |
| --- | --- | --- | --- | --- | --- |
| [Briar](https://code.briarproject.org/briar/briar) | Android messenger that exchanges messages directly over Bluetooth or Wi-Fi nearby and uses Tor when online. | unknown | Peer-to-peer via Bluetooth, Wi-Fi or Tor | GPL-3.0-only | active |
| [Hypercore](https://github.com/holepunchto/hypercore) | Replicable, signed append-only logs. | no | Log replication | MIT | active |
| [Hyperswarm](https://github.com/holepunchto/hyperswarm) | Peer discovery and encrypted connections using a DHT. | n/a | P2P transport | MIT | active |
| [Iroh](https://github.com/n0-computer/iroh) | QUIC connections addressed by public keys, with NAT traversal. | n/a | Direct / relay | MIT OR Apache-2.0 | active |
| [js-libp2p](https://github.com/libp2p/js-libp2p) | Composable transports, peer discovery and stream multiplexing. | n/a | P2P transport | Apache-2.0 | active |
| [Kubo (IPFS)](https://github.com/ipfs/kubo) | Go IPFS node for exchanging content-addressed blocks. | no | P2P / Bitswap | MIT OR Apache-2.0 | active |
| [LocalSend](https://github.com/localsend/localsend) | Transfers files and text between nearby devices on the same local network without internet or a cloud account. | n/a | Direct LAN transfer; no continuous sync | Apache-2.0 | active |
| [Nostr NIPs](https://github.com/nostr-protocol/nips) | Specifications for signed events shared via relays. | n/a | Client / relay | Public domain | active |
| [PeerJS](https://github.com/peers/peerjs) | A simpler WebRTC API for data and media connections. | n/a | WebRTC / signaling | MIT | active |
| [WebTorrent](https://github.com/webtorrent/webtorrent) | BitTorrent for browsers (WebRTC) and Node.js. | no | P2P file transfer | MIT | active |
| [y-webrtc](https://github.com/yjs/y-webrtc) | Connects Yjs documents over WebRTC; needs signaling. | optional | WebRTC peers | MIT | stale |

<a id="storage-persistence"></a>

## Storage & persistence

| Name | Description | CRDT | Sync | License | Status |
| --- | --- | --- | --- | --- | --- |
| [absurd-sql](https://github.com/jlongster/absurd-sql) | Stores SQLite database blocks in IndexedDB. | no | Local only | MIT | stale |
| [idb](https://github.com/jakearchibald/idb) | Promise-based IndexedDB API with TypeScript support. | no | Local only | ISC | active |
| [idb-keyval](https://github.com/jakearchibald/idb-keyval) | Small async key-value store backed by IndexedDB. | no | Local only | Apache-2.0 | active |
| [Level](https://github.com/Level/level) | Ordered key-value interface for Node.js and browsers. | no | Local only | MIT | active |
| [LightningFS](https://github.com/isomorphic-git/lightning-fs) | Browser filesystem backed by IndexedDB; useful with isomorphic-git. | no | Local only | MIT | active |
| [localForage](https://github.com/localForage/localForage) | Async browser storage with fallbacks to older APIs. | no | Local only | Apache-2.0 | stale |
| [MMKV](https://github.com/Tencent/MMKV) | Memory-mapped key-value storage for mobile and other native platforms. | no | Local only | BSD-3-Clause | active |
| [restic](https://github.com/restic/restic) | Creates and restores encrypted backups using a local disk or an optional remote repository. | n/a | Backup snapshots; local or remote storage | BSD-2-Clause | active |
| [sql.js](https://github.com/sql-js/sql.js) | In-memory SQLite compiled to WASM; import/export database bytes. | no | Manual export | MIT | active |
| [SQLocal](https://github.com/DallasHoff/sqlocal) | SQLite in a web worker, persisted to OPFS. | no | Local / cross-tab | MIT | active |
| [wa-sqlite](https://github.com/rhashimoto/wa-sqlite) | SQLite WASM with JavaScript VFS options for browser persistence. | no | Local only | MIT | active |
| [ZenFS](https://github.com/zen-fs/core) | Node-style filesystem with pluggable backends, including browser adapters. | no | Backend-dependent | LGPL-3.0-or-later | active |

<a id="applications"></a>

## Applications

| Name | Description | CRDT | Sync | License | Status |
| --- | --- | --- | --- | --- | --- |
| [Actual Budget](https://github.com/actualbudget/actual) | Personal budgeting with a local copy of the budget and optional server sync. | yes | Self-hosted server; optional E2EE | MIT | active |
| [AFFiNE](https://github.com/toeverything/AFFiNE) | Offline-capable workspace for documents, databases and whiteboards. | yes | Optional cloud / self-hosted | MIT + AFFiNE EE License | active |
| [Anytype (desktop)](https://github.com/anyproto/anytype-ts) | Encrypted knowledge workspace built on local objects and any-sync. | yes | P2P / sync nodes | ASAL-1.0 | active |
| [AppFlowy](https://github.com/AppFlowy-IO/AppFlowy) | Offline-capable desktop workspace with a Yrs-based collaborative data layer. | yes | AppFlowy Cloud / self-hosted | AGPL-3.0 | active |
| [Excalidraw](https://github.com/excalidraw/excalidraw) | Sketching whiteboard with browser autosave and an offline PWA. | unknown | Optional live collaboration | MIT | active |
| [FieldPulse](https://github.com/Onmaynec/FieldPulse) | Field-service PWA for recording work, checklists and photos offline after assignments are loaded. | no | IndexedDB queue; server sync with version conflict detection | MIT | beta |
| [Joplin (clients)](https://github.com/laurent22/joplin) | Offline-first notes and tasks; supports several sync targets and E2EE. | unknown | Optional server / cloud storage | AGPL-3.0-or-later | active |
| [Kiwix Reader (Desktop)](https://github.com/kiwix/kiwix-desktop) | Offline reader for Windows and Linux that opens downloaded ZIM snapshots of Wikipedia and other web resources. | n/a | Download or copy ZIM snapshots; no live sync | GPL-3.0 (desktop client); content licenses vary | active |
| [Logseq (DB version)](https://github.com/logseq/logseq) | Outliner and knowledge graph; database version and new RTC sync are experimental. | unknown | RTC (alpha) | AGPL-3.0 | beta |
| [Obsidian](https://github.com/obsidianmd/obsidian-releases) | Local Markdown vaults, with optional built-in or external file sync. | unknown | Optional Sync / file sync | Proprietary | active |
| [Organic Maps](https://github.com/organicmaps/organicmaps) | Offline maps for Android and iOS: download regions in advance for search, routing, GPS navigation and track recording without a connection. | n/a | Map downloads and updates; optional iCloud backup and sync on iOS | Apache-2.0 (code); separate map data terms | active |
| [Orkas](https://github.com/Orkas-AI/Orkas) | Desktop workspace for coordinating AI agents, with project files, history and outputs stored locally by default. | unknown | Optional cloud sync | MIT | active |
| [Planispan](https://github.com/planispan/planispan) | Measure PDF plans and export quantity takeoffs offline. Projects are saved locally in the browser or desktop app. | no | No server sync. Transfer project files manually. | MIT | active |
| [SiYuan](https://github.com/siyuan-note/siyuan) | Local personal knowledge base with block references and snapshots. | unknown | Optional cloud sync | AGPL-3.0 | active |
| [Trilium Notes](https://github.com/TriliumNext/Trilium) | Hierarchical notes and personal knowledge graphs; desktop and self-hosted sync. | unknown | Self-hosted sync server | AGPL-3.0 | active |

<a id="developer-tools"></a>

## Developer tools

| Name | Description | CRDT | Sync | License | Status |
| --- | --- | --- | --- | --- | --- |
| [Any-Sync Tools](https://github.com/anyproto/any-sync-tools) | Network configuration, connectivity diagnostics and space ACL inspection. | n/a | Any-Sync diagnostics | MIT | active |
| [DB Browser for SQLite](https://github.com/sqlitebrowser/sqlitebrowser) | Desktop GUI for inspecting and editing SQLite files. | n/a | Local inspection | MPL-2.0 OR GPL-3.0-or-later | active |
| [Loro Inspector](https://github.com/loro-dev/loro-inspector) | Explore Loro snapshots, document history and the change DAG. | n/a | Document inspection | MIT | stale |
| [OPFS Explorer](https://github.com/hasanbayatme/opfs-explorer) | Browser DevTools panel for browsing, exporting and editing OPFS files. | n/a | Local inspection | MIT | active |
| [SQLite Index Rehearsal](https://github.com/Onmaynec/Sqlite-index-rehearsal) | Benchmarks candidate SQLite indexes on local copies without modifying the original database. | n/a | No sync; local analysis | MIT | active |
| [SQLite Viewer](https://github.com/inloop/sqlite-viewer) | Browser-based viewer for SQLite database files. | n/a | Local inspection | Apache-2.0 | stale |
| [sqlite-utils](https://github.com/simonw/sqlite-utils) | CLI and Python library for inspecting, importing and transforming SQLite data. | n/a | Local inspection | Apache-2.0 | active |
| [Y-Sweet debugger](https://github.com/jamsocket/y-sweet/tree/main/debugger) | Inspect Yjs document contents and presence from the Y-Sweet project. | n/a | Y-Sweet diagnostics | MIT | stale |
| [Yjs Inspector](https://github.com/yjs/yjs-inspector) | Load a document, examine Yjs internals and export a snapshot. | n/a | Document inspection | MIT | active |

<a id="resources"></a>

## Resources

| Name | Description | CRDT | Sync | License | Status |
| --- | --- | --- | --- | --- | --- |
| [EdgeAtlas](https://github.com/Onmaynec/Edge-Atlas) | Reference corpus of engineering edge cases, with a downloadable searchable catalogue that runs without a server or internet access. | n/a | Downloadable snapshots; no sync | CC0-1.0 (corpus); MIT (code/docs) | active |

## Contributing

Found something missing or misleading? See [CONTRIBUTING.md](CONTRIBUTING.md). PRs in either English or Russian are welcome.

## License

The catalogue's original material is dedicated to the public domain under [CC0 1.0](LICENSE). Third-party projects retain their own licenses.

The point is to spend less time digging through bookmarks and more time building offline-capable software.

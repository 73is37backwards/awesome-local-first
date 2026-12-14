# Awesome Local-First

[English](README.md) · **Русский**

[![Catalogue validation](https://github.com/Onmaynec/awesome-local-first/actions/workflows/validate.yml/badge.svg)](https://github.com/Onmaynec/awesome-local-first/actions/workflows/validate.yml)
[![License: CC0](https://img.shields.io/badge/license-CC0--1.0-lightgrey.svg)](LICENSE)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

Курируемый каталог инструментов и материалов по local-first и offline-first разработке.

Данные на устройстве должны оставаться полезными без сети. Синхронизация — не обязательное условие для работы. Здесь можно сравнить подходы, а не только собрать закладки: у каждой записи есть сведения о конфликтах, синхронизации, лицензии и состоянии проекта.

**82 записей · 9 категорий.**

## Как предложить проект

1. Откройте [задачи для первого вклада](https://github.com/Onmaynec/awesome-local-first/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22) или предложите свой проект: пришлите ссылку и объясните, что работает без сети и зачем нужна синхронизация, если она есть.
2. Для PR добавьте запись в `data/entries.json` на двух языках, приложите ссылку на первоисточник и обновите оба README командой `python scripts/render.py`. [Пример: добавление Orkas](https://github.com/Onmaynec/awesome-local-first/pull/3).

## Содержание

- [CRDT-библиотеки](#crdt-libraries) (8)
- [Движки синхронизации БД](#sync-engines) (8)
- [Full-stack фреймворки](#full-stack-frameworks) (8)
- [Локальные базы данных](#local-databases) (10)
- [P2P и сети](#p2p-networking) (11)
- [Хранение и сохранность данных](#storage-persistence) (12)
- [Приложения](#applications) (15)
- [Инструменты разработчика](#developer-tools) (9)
- [Ресурсы](#resources) (1)
- [Сравнение движков](docs/comparison.ru.md)
- [Как дополнить каталог](CONTRIBUTING.md#ru)
- [План развития](ROADMAP.md)

## Обозначения

**CRDT:** yes — встроены, no — не предусмотрены, optional — отдельная интеграция, unknown — не подтверждено, n/a — неприменимо.

**Sync:** модель синхронизации, а не гарантия полноценной офлайн-работы. Лицензия относится к указанному репозиторию или компоненту; сервисы могут иметь другие условия.

**Status:** active — недавняя активность, beta — экспериментальная стадия, stale — не было push более 365 дней, archived — архивирован, dead — ссылка возвращает 404/410. Это ориентиры, не оценка качества.

Источники метаданных доступны в [JSON](data/entries.json). Неизвестные данные обозначаются как unknown.

<a id="crdt-libraries"></a>

## CRDT-библиотеки

| Название | Описание | CRDT | Sync | Лицензия | Статус |
| --- | --- | --- | --- | --- | --- |
| [Automerge](https://github.com/automerge/automerge) | Совместно редактируемые JSON-подобные документы с автоматическим слиянием. | yes | Транспорт отдельно | MIT | active |
| [Collabs](https://github.com/composablesys/collabs) | Композиция совместно редактируемых структур данных в TypeScript. | yes | Своя сеть | Apache-2.0 | stale |
| [Diamond Types](https://github.com/josephg/diamond-types) | Экспериментальная Rust-библиотека для совместного редактирования текста. | yes | Транспорт отдельно | ISC | beta |
| [json-joy](https://github.com/streamich/json-joy) | Реализация JSON CRDT и инструменты редактирования. | yes | Транспорт отдельно | Apache-2.0 (package) | active |
| [Loro](https://github.com/loro-dev/loro) | CRDT для совместной работы с JSON, текстом и историей версий. | yes | Транспорт отдельно | MIT | active |
| [Rust CRDT](https://github.com/rust-crdt/rust-crdt) | Сериализуемые CRDT-примитивы Rust: множества, регистры, счётчики. | yes | Транспорт отдельно | Apache-2.0 | stale |
| [Yjs](https://github.com/yjs/yjs) | Общие типы для текста, массивов и словарей; много интеграций с редакторами. | yes | Провайдеры / P2P | MIT | active |
| [Yrs](https://github.com/y-crdt/y-crdt) | Реализация Yjs на Rust с привязками для других языков. | yes | Провайдеры / свой транспорт | MIT | active |

<a id="sync-engines"></a>

## Движки синхронизации БД

| Название | Описание | CRDT | Sync | Лицензия | Статус |
| --- | --- | --- | --- | --- | --- |
| [Apache CouchDB](https://github.com/apache/couchdb) | Документная JSON-БД с репликацией между независимыми узлами. | no | HTTP-репликация | Apache-2.0 | active |
| [Couchbase Sync Gateway](https://github.com/couchbase/sync_gateway) | Синхронизация и управление доступом для клиентов Couchbase Lite. | no | Клиент/сервер | Mixed incl. BUSL-1.1 | active |
| [cr-sqlite](https://github.com/vlcn-io/cr-sqlite) | Расширяет SQLite реплицируемыми таблицами для нескольких авторов. | yes | Транспорт отдельно | MIT | active |
| [Electric](https://github.com/neondatabase/electric) | Передаёт подмножества данных Postgres клиентам; только чтение. | no | Сервер → клиент (HTTP) | Apache-2.0 | active |
| [PowerSync](https://github.com/powersync-ja/powersync-service) | Синхронизация серверной БД с SQLite и клиентская очередь записи. | no | Сервер + очередь записи | Apache-2.0 (service) | active |
| [RxDB](https://github.com/pubkey/rxdb) | Реактивная клиентская БД с настраиваемой push/pull-репликацией. | optional | Свой сервер / плагины | Apache-2.0 (core) | active |
| [Triplit](https://github.com/aspen-cloud/triplit) | Общая база для сервера и клиента с подписками и слиянием полей. | yes | WebSocket, клиент/сервер | AGPL-3.0 | active |
| [Zero](https://github.com/rocicorp/mono) | Реактивные запросы и серверное согласование; после отключения только чтение. | no | Серверное согласование | Apache-2.0 (repo) | active |

<a id="full-stack-frameworks"></a>

## Full-stack фреймворки

| Название | Описание | CRDT | Sync | Лицензия | Статус |
| --- | --- | --- | --- | --- | --- |
| [DXOS](https://github.com/dxos/dxos) | SDK децентрализованных приложений с графовым хранилищем ECHO и совместной работой. | yes | P2P / WebRTC | FSL-1.1-Apache-2.0 | active |
| [Evolu](https://github.com/evoluhq/evolu) | Слой данных на SQLite с шифрованной репликацией изменений и собственными ретрансляторами. | yes | Шифрованные ретрансляторы | MIT | active |
| [GUN](https://github.com/amark/gun) | Децентрализованный граф данных с офлайн-хранением и модулями идентификации и безопасности. | yes | P2P / узлы-ретрансляторы | Zlib OR MIT OR Apache-2.0 | active |
| [Instant](https://github.com/instantdb/instant) | Реляционные запросы, офлайн-кэширование, оптимистичные изменения, авторизация и presence. | unknown | Клиент/сервер | Apache-2.0 | active |
| [Jazz](https://github.com/garden-co/jazz) | Реляционный слой данных с подключаемым офлайн-клиентом и декларативными правами (2.0 beta). | unknown | Серверное согласование | MIT | beta |
| [LiveStore](https://github.com/livestorejs/livestore) | Реактивное состояние SQLite на основе синхронизируемого журнала событий. | no | Журнал событий / провайдер | Apache-2.0 | beta |
| [NextGraph](https://github.com/nextgraph-org/nextgraph-rs) | Шифрованный P2P-фреймворк для RDF, форматированного текста и документов; зеркало GitHub. | yes | P2P / брокеры | MIT OR Apache-2.0 | beta |
| [Verdant](https://github.com/a-type/verdant) | Типизированные документы в IndexedDB, опциональный сервер синхронизации и presence. | yes | HTTP / WebSocket | MIT | beta |

<a id="local-databases"></a>

## Локальные базы данных

| Название | Описание | CRDT | Sync | Лицензия | Статус |
| --- | --- | --- | --- | --- | --- |
| [Apache PouchDB](https://github.com/apache/pouchdb) | Документная БД для браузера, совместимая с протоколом репликации CouchDB. | no | Репликация CouchDB | Apache-2.0 | active |
| [Dexie.js](https://github.com/dexie/Dexie.js) | Обёртка IndexedDB с реактивными запросами; синхронизация через опциональный Dexie Cloud. | no | Опциональный Dexie Cloud | Apache-2.0 (library) | active |
| [Fireproof](https://github.com/fireproof-storage/fireproof) | Встраиваемая документная БД с Merkle CRDT и шифрованной контентно-адресуемой синхронизацией. | yes | Шлюзы хранилищ | Apache-2.0 | active |
| [ForgeDB](https://github.com/Onmaynec/ForgeDB) | Встраиваемое key-value хранилище на Rust с транзакциями, журналом записи и восстановлением после сбоев. | no | Нет встроенной синхронизации | MIT | active |
| [OrbitDB](https://github.com/orbitdb/orbitdb) | Распределённые журналы, документы и key-value хранилища на Merkle CRDT. | yes | IPFS / libp2p | MIT | active |
| [PGlite](https://github.com/electric-sql/pglite) | PostgreSQL в WebAssembly с опциональным постоянным хранилищем и реактивными запросами. | no | Опциональная доставка чтений Electric | Apache-2.0 (wrapper) | beta |
| [Realm JS (community)](https://github.com/realm/realm-js/tree/community) | Локальная объектная БД для JS/TS; community-сборка не включает прекращённый Atlas Device Sync. | no | Нет в community-сборке | Apache-2.0 | active |
| [SQLite](https://sqlite.org/) | Встраиваемый SQL-движок и формат файлов приложения; без встроенной сетевой репликации. | no | Нет; реализуется приложением | Public domain | active |
| [TinyBase](https://github.com/tinyplex/tinybase) | Реактивное хранилище таблиц и ключей с CRDT MergeableStore и адаптерами сохранения. | yes | Синхронизаторы / адаптеры | MIT | active |
| [WatermelonDB](https://github.com/Nozbe/WatermelonDB) | Реактивная БД на основе SQLite для React и React Native; нужен собственный сервер синхронизации. | no | Push/pull API | MIT | active |

<a id="p2p-networking"></a>

## P2P и сети

| Название | Описание | CRDT | Sync | Лицензия | Статус |
| --- | --- | --- | --- | --- | --- |
| [Briar](https://code.briarproject.org/briar/briar) | Мессенджер для Android: поблизости передаёт сообщения по Bluetooth или Wi-Fi, через интернет использует Tor. | unknown | Напрямую через Bluetooth, Wi-Fi или Tor | GPL-3.0-only | active |
| [Hypercore](https://github.com/holepunchto/hypercore) | Реплицируемые подписанные журналы с добавлением в конец. | no | Репликация журнала | MIT | active |
| [Hyperswarm](https://github.com/holepunchto/hyperswarm) | Поиск узлов и шифрованные соединения через DHT. | n/a | P2P-транспорт | MIT | active |
| [Iroh](https://github.com/n0-computer/iroh) | QUIC-соединения по публичным ключам с обходом NAT. | n/a | Прямое / ретранслятор | MIT OR Apache-2.0 | active |
| [js-libp2p](https://github.com/libp2p/js-libp2p) | Комбинируемые транспорты, поиск узлов и мультиплексирование потоков. | n/a | P2P-транспорт | Apache-2.0 | active |
| [Kubo (IPFS)](https://github.com/ipfs/kubo) | IPFS-узел на Go для обмена контентно-адресуемыми блоками. | no | P2P / Bitswap | MIT OR Apache-2.0 | active |
| [LocalSend](https://github.com/localsend/localsend) | Передаёт файлы и текст между устройствами в одной локальной сети без интернета и облачного аккаунта. | n/a | Прямая передача по локальной сети; без постоянной синхронизации | Apache-2.0 | active |
| [Nostr NIPs](https://github.com/nostr-protocol/nips) | Спецификации подписанных событий, передаваемых через ретрансляторы. | n/a | Клиент / ретранслятор | Public domain | active |
| [PeerJS](https://github.com/peers/peerjs) | Упрощённый API WebRTC для передачи данных и медиа. | n/a | WebRTC / сигнализация | MIT | active |
| [WebTorrent](https://github.com/webtorrent/webtorrent) | BitTorrent для браузеров (WebRTC) и Node.js. | no | P2P-передача файлов | MIT | active |
| [y-webrtc](https://github.com/yjs/y-webrtc) | Соединяет документы Yjs по WebRTC; нужна сигнализация. | optional | WebRTC-узлы | MIT | stale |

<a id="storage-persistence"></a>

## Хранение и сохранность данных

| Название | Описание | CRDT | Sync | Лицензия | Статус |
| --- | --- | --- | --- | --- | --- |
| [absurd-sql](https://github.com/jlongster/absurd-sql) | Хранит блоки базы SQLite в IndexedDB. | no | Только локально | MIT | stale |
| [idb](https://github.com/jakearchibald/idb) | API IndexedDB на промисах с поддержкой TypeScript. | no | Только локально | ISC | active |
| [idb-keyval](https://github.com/jakearchibald/idb-keyval) | Небольшое асинхронное key-value хранилище на IndexedDB. | no | Только локально | Apache-2.0 | active |
| [Level](https://github.com/Level/level) | Упорядоченное key-value хранилище для Node.js и браузеров. | no | Только локально | MIT | active |
| [LightningFS](https://github.com/isomorphic-git/lightning-fs) | Файловая система браузера на IndexedDB, полезна с isomorphic-git. | no | Только локально | MIT | active |
| [localForage](https://github.com/localForage/localForage) | Асинхронное хранилище браузера с запасными API. | no | Только локально | Apache-2.0 | stale |
| [MMKV](https://github.com/Tencent/MMKV) | Key-value хранилище на mmap для мобильных и других нативных платформ. | no | Только локально | BSD-3-Clause | active |
| [restic](https://github.com/restic/restic) | Создаёт и восстанавливает зашифрованные резервные копии на локальном диске или в удалённом хранилище. | n/a | Снимки резервных копий; локальное или удалённое хранилище | BSD-2-Clause | active |
| [sql.js](https://github.com/sql-js/sql.js) | SQLite в памяти через WASM; импорт и экспорт файла базы. | no | Ручной экспорт | MIT | active |
| [SQLocal](https://github.com/DallasHoff/sqlocal) | SQLite в веб-воркере с сохранением в OPFS. | no | Локально / между вкладками | MIT | active |
| [wa-sqlite](https://github.com/rhashimoto/wa-sqlite) | SQLite WASM с JavaScript VFS для хранения в браузере. | no | Только локально | MIT | active |
| [ZenFS](https://github.com/zen-fs/core) | Файловая система в стиле Node.js со сменными бэкендами, включая браузер. | no | Зависит от бэкенда | LGPL-3.0-or-later | active |

<a id="applications"></a>

## Приложения

| Название | Описание | CRDT | Sync | Лицензия | Статус |
| --- | --- | --- | --- | --- | --- |
| [Actual Budget](https://github.com/actualbudget/actual) | Личный бюджет с локальной копией данных и синхронизацией через сервер. | yes | Свой сервер; опциональное E2EE | MIT | active |
| [AFFiNE](https://github.com/toeverything/AFFiNE) | Рабочее пространство для документов, баз и досок с офлайн-режимом. | yes | Облако / свой сервер | MIT + AFFiNE EE License | active |
| [Anytype (desktop)](https://github.com/anyproto/anytype-ts) | Шифрованное пространство знаний на локальных объектах и any-sync. | yes | P2P / узлы синхронизации | ASAL-1.0 | active |
| [AppFlowy](https://github.com/AppFlowy-IO/AppFlowy) | Рабочее пространство с офлайн-режимом и слоем совместных данных на Yrs. | yes | AppFlowy Cloud / свой сервер | AGPL-3.0 | active |
| [Excalidraw](https://github.com/excalidraw/excalidraw) | Доска для набросков с автосохранением в браузере и офлайн-PWA. | unknown | Опциональная совместная работа | MIT | active |
| [FieldPulse](https://github.com/Onmaynec/FieldPulse) | PWA для выездных работ: после загрузки заданий можно без сети заполнять чек-листы и прикладывать фото. | no | Очередь IndexedDB; серверная синхронизация с выявлением конфликтов версий | MIT | beta |
| [Joplin (clients)](https://github.com/laurent22/joplin) | Офлайн-заметки и задачи, несколько способов синхронизации и E2EE. | unknown | Сервер / облачное хранилище | AGPL-3.0-or-later | active |
| [Kiwix Reader (Desktop)](https://github.com/kiwix/kiwix-desktop) | Офлайн-читалка для Windows и Linux: открывает заранее скачанные ZIM-снимки Википедии и других веб-ресурсов. | n/a | Загрузка или копирование ZIM-снимков; без непрерывной синхронизации | GPL-3.0 (desktop client); content licenses vary | active |
| [Logseq (DB version)](https://github.com/logseq/logseq) | Аутлайнер и граф знаний; версия с БД и новый RTC экспериментальны. | unknown | RTC (alpha) | AGPL-3.0 | beta |
| [Obsidian](https://github.com/obsidianmd/obsidian-releases) | Локальные хранилища Markdown с опциональной встроенной или внешней синхронизацией. | unknown | Опциональная Sync / файлы | Proprietary | active |
| [Organic Maps](https://github.com/organicmaps/organicmaps) | Карты для Android и iOS: после загрузки региона поиск, маршруты, GPS-навигация и запись треков работают без сети. | n/a | Загрузка и обновление карт; опциональные копирование и синхронизация через iCloud на iOS | Apache-2.0 (code); separate map data terms | active |
| [Orkas](https://github.com/Orkas-AI/Orkas) | Рабочая среда для координации ИИ-агентов. Файлы проектов, история и результаты по умолчанию хранятся на устройстве. | unknown | Опциональная облачная синхронизация | MIT | active |
| [Planispan](https://github.com/planispan/planispan) | Обмер чертежей в PDF и экспорт ведомостей объёмов работ без подключения к сети. Проекты хранятся локально в браузере или настольном приложении. | no | Без синхронизации с сервером. Файлы проектов переносятся вручную. | MIT | active |
| [SiYuan](https://github.com/siyuan-note/siyuan) | Локальная база знаний с блочными ссылками и снимками данных. | unknown | Опциональная облачная синхронизация | AGPL-3.0 | active |
| [Trilium Notes](https://github.com/TriliumNext/Trilium) | Иерархические заметки и граф знаний; настольный клиент и свой сервер синхронизации. | unknown | Свой сервер синхронизации | AGPL-3.0 | active |

<a id="developer-tools"></a>

## Инструменты разработчика

| Название | Описание | CRDT | Sync | Лицензия | Статус |
| --- | --- | --- | --- | --- | --- |
| [Any-Sync Tools](https://github.com/anyproto/any-sync-tools) | Настройка сети, диагностика соединений и просмотр ACL пространства. | n/a | Диагностика Any-Sync | MIT | active |
| [DB Browser for SQLite](https://github.com/sqlitebrowser/sqlitebrowser) | Настольный интерфейс для просмотра и редактирования файлов SQLite. | n/a | Локальный просмотр | MPL-2.0 OR GPL-3.0-or-later | active |
| [Loro Inspector](https://github.com/loro-dev/loro-inspector) | Просмотр снимков Loro, истории документа и графа изменений. | n/a | Просмотр документа | MIT | stale |
| [OPFS Explorer](https://github.com/hasanbayatme/opfs-explorer) | Панель DevTools для просмотра, экспорта и редактирования файлов OPFS. | n/a | Локальный просмотр | MIT | active |
| [SQLite Index Rehearsal](https://github.com/Onmaynec/Sqlite-index-rehearsal) | Сравнивает варианты индексов SQLite на локальных копиях, не меняя исходную базу. | n/a | Без синхронизации; локальный анализ | MIT | active |
| [SQLite Viewer](https://github.com/inloop/sqlite-viewer) | Просмотр файлов SQLite в браузере. | n/a | Локальный просмотр | Apache-2.0 | stale |
| [sqlite-utils](https://github.com/simonw/sqlite-utils) | CLI и Python-библиотека для просмотра, импорта и преобразования данных SQLite. | n/a | Локальный просмотр | Apache-2.0 | active |
| [Y-Sweet debugger](https://github.com/jamsocket/y-sweet/tree/main/debugger) | Просмотр содержимого Yjs-документов и состояния присутствия в Y-Sweet. | n/a | Диагностика Y-Sweet | MIT | stale |
| [Yjs Inspector](https://github.com/yjs/yjs-inspector) | Загрузка документа, изучение внутреннего состояния Yjs и экспорт снимка. | n/a | Просмотр документа | MIT | active |

<a id="resources"></a>

## Ресурсы

| Название | Описание | CRDT | Sync | Лицензия | Статус |
| --- | --- | --- | --- | --- | --- |
| [EdgeAtlas](https://github.com/Onmaynec/Edge-Atlas) | Корпус пограничных случаев для разработчиков. Скачиваемый каталог с поиском работает без сервера и интернета. | n/a | Скачиваемые снимки; без синхронизации | CC0-1.0 (corpus); MIT (code/docs) | active |

## Участие

Предложите ссылку или исправление — см. [правила](CONTRIBUTING.md#ru). PR на русском или английском приветствуются.

## Лицензия

Содержимое каталога доступно по [CC0 1.0](LICENSE). Условия лицензирования сторонних проектов не меняются.

Хочется, чтобы выбирать архитектуру было проще, чем искать её по закладкам.

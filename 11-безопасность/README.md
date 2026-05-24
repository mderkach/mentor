# 🔐 11. Безопасность

В этом разделе ты разбираешь безопасность фронтенда не как «отдельную фичу, которую делают перед релизом», а как фон, в котором ты пишешь обычный код. Большая часть клиентских уязвимостей — это не «хакер сломал шифрование», а маленькая ошибка в подстановке HTML, в выборе хранилища для токена, в передаче URL.

Маршрут собран по уровням. На intern — что вообще атакуют, что такое origin, кто кому что обещает. На junior — XSS, URL, куки, CORS: всё, что ловят в боевом коде в первую очередь. На middle — CSP, Trusted Types, OAuth, prototype pollution. На senior — изоляция, цепочка поставок, командные процессы.

---

## Статус раздела

- Домен: `🟢 Готов`
- Уроки: `🟢 Готовы`
- Задачи: `⚪ В подготовке`
- Материалы: `🟡 Частично готовы`

## С чего начать

- Если безопасность для тебя сейчас выглядит как «штука для админов и банков», начинай с [11.1 Зачем безопасность фронтенда и модель угроз](./10-intern/11.1-зачем-безопасность-фронтенда-и-модель-угроз.md). Это не про инструменты, это про картину целиком.
- Если уже пишешь продуктовый код и хочешь убедиться, что не оставляешь типовых дыр — иди в [11.2 XSS](./20-junior/11.2-xss-и-работа-с-пользовательским-html.md) и [11.4 куки, токены и CSRF](./20-junior/11.4-куки-токены-и-csrf.md). Это база, на которой строится всё остальное.
- Если задача — спроектировать защиту на уровне приложения, начинай с [11.6 CSP, clickjacking и mixed content](./30-middle/11.6-csp-clickjacking-и-mixed-content.md) и [11.10 SRI и цепочка поставок](./40-senior/11.10-sri-и-цепочка-поставок-зависимостей.md).
- Перед этим доменом полезно уверенно пройти [1. HTML](../01-html/README.md), [3. JavaScript](../03-javascript/README.md), [4. DOM и Browser](../04-dom-и-browser/README.md). На intern-уровне хватит понимания, как страница загружается и какие данные приходят с сервера.

---

## Как проходить раздел

- Идти по уровням: **Стажёр → Junior → Middle → Senior**.
- На intern фокус прост: что мы вообще защищаем, кто такой атакующий, что такое origin. Один обзорный урок.
- На junior — четыре обязательных темы: XSS, URL, куки/CSRF, CORS/postMessage. Это самые частые точки реальных атак на продуктовом фронте.
- На middle — расширенная защита: CSP, Trusted Types, OAuth, prototype pollution. Темы, где недостаточно «писать аккуратно», нужны выбор и проектирование.
- На senior — изоляция (sandbox, Permissions, COOP/COEP), цепочка поставок (SRI, audit, provenance), процессы команды.
- Безопасность сильно связана с инфраструктурой (заголовки приходят оттуда), статическим анализом (часть проверок — там), архитектурой (BFF и границы доверия). Соседние домены — рядом.

---

## Что входит в раздел, а что вынесено в соседние

Безопасность естественно пересекается с другими доменами. Здесь — про сами клиентские атаки и защиты. Соседние темы — рядом.

| Тема | Что разбираем здесь | Где лежит продолжение |
|---|---|---|
| XSS, CSRF, CORS, postMessage, OAuth, prototype pollution | Полный маршрут intern → senior внутри `11-безопасность` | Внутри раздела |
| HTML-семантика безопасных вставок, security в HTML-шаблонах | Глубокая HTML-сторона CSP/TT/iframes — на senior HTML | [1.4.2 XSS в HTML](../01-html/40-senior/1.4.2-XSS-в-HTML-шаблонах-и-пользовательском-контенте.md), [1.4.3 CSP в HTML](../01-html/40-senior/1.4.3-CSP-практика-для-фронтенда.md), [1.4.4 Безопасное встраивание](../01-html/40-senior/1.4.4-Безопасное-встраивание-сторонних-ресурсов-и-изоляция.md), [1.4.5 Trusted Types](../01-html/40-senior/1.4.5-Trusted-Types-и-контроль-DOM-sinks.md) |
| HTTP-заголовки, security middleware | Какие заголовки и зачем — здесь | Откуда они подаются: [7.6 production-сборка](../07-infrastructure/30-middle/core/7.6-code-splitting-source-maps-и-диагностика-сборки.md), [7.11 стандарты команды](../07-infrastructure/40-senior/team-rules/7.11-стандарты-команды-и-обязательные-проверки.md) |
| Линты на безопасные паттерны | Какие правила имеют смысл | [8.2 ESLint](../08-static-analysis/20-junior/8.2-eslint-typescript-eslint-stylelint-и-flat-config.md) |
| Защита OAuth-потоков на фронте | Поток, PKCE, state, redirect — здесь | Серверная сторона OAuth/OIDC, JWT-верификация — выходит из scope |
| Зависимости и lockfile | Цепочка поставок, SRI, audit | [7.7 pnpm workspaces](../07-infrastructure/30-middle/core/7.7-workspaces-границы-monorepo-и-dependency-graph.md), [7.8 CI и release flow](../07-infrastructure/30-middle/core/7.8-preview-environments-cache-и-release-flow.md) |
| BFF, границы доверия | OAuth/BFF паттерн упомянут | Архитектурная сторона: [10.7 BFF и DTO mapping](../10-архитектура/30-middle/10.7-bff-и-dto-mapping.md) |

---

## Связь с соседними разделами

| Раздел | Зачем заглядывать |
|---|---|
| [1. HTML](../01-html/README.md) | Семантика тегов, формы, безопасные вставки в HTML. Часть тем security расширена на senior-уровне HTML. |
| [3. JavaScript](../03-javascript/README.md) | `Object.create(null)`, `structuredClone`, прототипы, `eval`/`Function` — отсюда. |
| [4. DOM и Browser](../04-dom-и-browser/README.md) | Хранилища, события, page lifecycle, Permissions API — соседи. |
| [7. Infrastructure](../07-infrastructure/README.md) | Заголовки и CSP подаются оттуда, аудит зависимостей и `--frozen-lockfile` живут там же. |
| [8. Static Analysis](../08-static-analysis/README.md) | `eslint-plugin-no-unsanitized`, secret-сканеры — там. |
| [10. Архитектура](../10-архитектура/README.md) | BFF и границы доверия для SPA — там. |

---

## Основной маршрут

### ⚪ Стажёр

- [11.1 Зачем безопасность фронтенда и модель угроз](./10-intern/11.1-зачем-безопасность-фронтенда-и-модель-угроз.md)

### 🟢 Junior

- [11.2 XSS и работа с пользовательским HTML](./20-junior/11.2-xss-и-работа-с-пользовательским-html.md)
- [11.3 Безопасные ссылки, URL и open redirect](./20-junior/11.3-безопасные-ссылки-url-и-open-redirect.md)
- [11.4 Куки, токены и CSRF](./20-junior/11.4-куки-токены-и-csrf.md)
- [11.5 CORS и postMessage](./20-junior/11.5-cors-и-postmessage.md)

### 🟡 Middle

- [11.6 CSP, clickjacking и mixed content](./30-middle/11.6-csp-clickjacking-и-mixed-content.md)
- [11.7 Trusted Types и DOM XSS sinks](./30-middle/11.7-trusted-types-и-dom-xss-sinks.md)
- [11.8 OAuth и OIDC во фронте](./30-middle/11.8-oauth-oidc-во-фронте.md)
- [11.9 Prototype pollution и опасные JS-паттерны](./30-middle/11.9-prototype-pollution-и-опасные-js-паттерны.md)

### 🔵 Senior

- [11.10 SRI и цепочка поставок зависимостей](./40-senior/11.10-sri-и-цепочка-поставок-зависимостей.md)
- [11.11 Изоляция, iframe sandbox и Permissions](./40-senior/11.11-изоляция-iframe-sandbox-и-permissions.md)
- [11.12 Команда и безопасность как процесс](./40-senior/11.12-команда-и-безопасность-как-процесс.md)

---

## Ожидания по уровням

| Уровень | Что должен уметь |
|---|---|
| Стажёр | Объяснять, что такое origin и same-origin policy. Понимать, кто такой атакующий и какие три вещи он атакует (сессию, данные, действия). Видеть, где фронт может «обнулить» аккуратный бэк. |
| Junior | Различать виды XSS и ловить их на ревью. Безопасно работать с URL, ссылками, `target="_blank"`. Понимать флаги cookie и осознанно выбирать хранилище для токена. Различать, что закрывает CORS, а что — CSRF-токен. Безопасно обрабатывать `postMessage`. |
| Middle | Проектировать CSP с nonce/strict-dynamic и внедрять её через Report-Only. Подключать Trusted Types и DOMPurify как одну политику. Понимать поток Authorization Code + PKCE и где живут атаки. Распознавать prototype pollution и опасные JS-паттерны на ревью. |
| Senior | Проектировать встраивание сторонних виджетов с минимумом полномочий (sandbox, allow, Permissions-Policy). Понимать, когда нужна cross-origin isolation. Строить процесс защиты от supply-chain атак: lockfile, audit, overrides, provenance. Встраивать безопасность в обычный процесс команды: threat modeling lite, security review, incident response. |

---

[← На главную](../README.md)

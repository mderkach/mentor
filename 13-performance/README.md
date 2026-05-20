# 🚀 13. Performance

Производительность во фронте — это не «зелёный балл Lighthouse» и не «оптимизация перед релизом». Это базовое инженерное качество интерфейса: насколько быстро пользователь видит главный контент, насколько отзывчиво кликается, и не «прыгает» ли вёрстка под палец. Тот же набор, который делает интерфейс просто лучше — для всех, не только для людей с медленным интернетом или старым смартфоном.

Маршрут собран по уровням. На intern — зачем performance вообще и что такое Core Web Vitals. На junior — как браузер рисует страницу, как загружаются ресурсы, как работают картинки и бандл. На middle — точечная работа с LCP / INP / CLS и кэширование. На senior — измерения, бюджеты, процесс команды.

---

## Статус раздела

- Домен: `🟢 Готов`
- Уроки: `🟢 Готовы`
- Задачи: `⚪ В подготовке`
- Материалы: `🟡 Частично готовы`

## С чего начать

- Если performance для тебя пока выглядит как «непонятный набор метрик» — начни с [13.1 Зачем performance и CWV](./10-intern/13.1-зачем-performance-и-cwv.md). Это про картину целиком, без оптимизаций.
- Если уже пишешь продуктовый код и хочешь понять, что **браузер реально делает** при загрузке страницы — [13.2 Как браузер рисует страницу](./20-junior/13.2-как-браузер-рисует-страницу.md).
- Если у тебя уже горит конкретная страница — выбирай метрику из триады: [13.6 LCP](./30-middle/13.6-lcp-и-первый-экран.md), [13.7 INP](./30-middle/13.7-inp-и-долгие-задачи.md) или [13.8 CLS](./30-middle/13.8-cls-и-визуальная-стабильность.md).
- Если задача — выстроить процесс на уровне команды, начинай с [13.12 Performance как процесс команды](./40-senior/13.12-performance-как-процесс-команды.md).
- Перед этим доменом полезно уверенно пройти [1. HTML](../01-html/README.md), [2. CSS](../02-css/README.md), [3. JavaScript](../03-javascript/README.md) и [4. DOM и Browser](../04-dom-и-browser/README.md). Performance строится на понимании, как браузер работает в принципе.

---

## Как проходить раздел

- Идти по уровням: **Стажёр → Junior → Middle → Senior**.
- На intern — один обзорный урок: что такое CWV, на чём всё держится, какие мифы не таскать.
- На junior — четыре темы: как браузер рисует страницу, как загружаются ресурсы, картинки и медиа, бандл и code splitting. Это база, после которой видно, **где** медленно.
- На middle — четыре темы, по одной на каждую сторону триады CWV (LCP, INP, CLS) + кэширование как четвёртая опора.
- На senior — три темы: профилирование и измерения, бюджеты и регрессии, процесс команды.
- Performance сильно связан с инфраструктурой и архитектурой. На определённом уровне CSR-оптимизации упираются в потолок, и нужны SSR / RSC / islands — это уже архитектурные решения, не точечные фиксы.

---

## Что входит в раздел, а что вынесено в соседние

| Тема | Что разбираем здесь | Где лежит продолжение |
|---|---|---|
| Critical rendering path, layout/paint/composite | Полный разбор внутри 13-performance | DOM-сторона производительности — [4.7 Производительность DOM и анимаций](../04-dom-и-browser/30-middle/4.7-браузер-devtools-и-отладка-рендера.md), [4.13 Производительность DOM критично](../04-dom-и-browser/40-senior/4.13-правила-работы-с-browser-api-и-политики-платформы.md) |
| Resource hints (preload / prefetch / preconnect) | Здесь — как ими пользоваться | HTML-сторона тегов — [1.3.5 Resource Hints](../01-html/30-middle/1.3.5-Resource-Hints-и-приоритеты-загрузки.md) |
| Bundle, code splitting, tree shaking | Здесь — стратегия и проверки | Сборка и `sideEffects` — [7.6 Production bundle](../07-infrastructure/30-middle/core/7.6-code-splitting-source-maps-и-диагностика-сборки.md), [7.4 Bundlers и dev-server](../07-infrastructure/20-junior/core/7.4-build-systems-и-env.md) |
| Картинки, форматы, srcset | Здесь — выбор формата и адаптив | HTML-теги картинок — [1.1.5 Ссылки и изображения](../01-html/10-intern/1.1.5-Ссылки-и-изображения.md), [1.3.10 Графика в HTML](../01-html/30-middle/1.3.10-Графика-в-HTML-svg-canvas-image-maps.md) |
| Web Workers, scheduler, requestIdleCallback | Здесь — для INP | Event loop — [3.12 Event Loop и асинхронность](../03-javascript/30-middle/3.12-event-loop-microtasks-timers-и-requestanimationframe.md), [3.21 Concurrent JS и scheduler](../03-javascript/40-senior/3.21-advanced-scheduling-priorities-yielding-и-rendering-budgets.md) |
| Service Worker и кэширование | Здесь — как стратегия и kill switch | Полный SW и offline-сценарии — [4.10 Service Workers и offline](../04-dom-и-browser/40-senior/4.10-workers-service-worker-и-offline-стратегии-на-масштабе-приложения.md) |
| React-мемоизация, useTransition | Здесь — связь с INP | React-сторона глубоко — [6.8 Performance в React](../06-ui-frameworks/40-senior/react/6.8-react-оптимизация-приложений.md) |
| SSR / RSC / islands | Здесь — как стратегический выбор | Архитектура BFF / DTO — [10.7 BFF и DTO](../10-архитектура/30-middle/10.7-bff-и-dto-mapping.md) |
| CI: size-limit, Lighthouse CI | Здесь — как ставить и не превратить в формальность | Pre-PR и pipeline — [8.1 Что такое статический анализ](../08-static-analysis/10-intern/8.1-линтинг-и-форматирование-как-быстрая-обратная-связь.md) |

---

## Связь с соседними разделами

| Раздел | Зачем заглядывать |
|---|---|
| [1. HTML](../01-html/README.md) | Resource hints, формы картинок, тег `<picture>`, lazy loading. |
| [2. CSS](../02-css/README.md) | `aspect-ratio`, `content-visibility`, `will-change`, анимации через `transform`. |
| [3. JavaScript](../03-javascript/README.md) | Event loop, scheduler, async, динамические импорты. |
| [4. DOM и Browser](../04-dom-и-browser/README.md) | DOM-API, fetch, AbortController, IntersectionObserver, Service Worker. |
| [6. UI Frameworks](../06-ui-frameworks/README.md) | React lazy/Suspense, useTransition, useDeferredValue, React Compiler. |
| [7. Infrastructure](../07-infrastructure/README.md) | Сборка, CDN, заголовки, релизы. |
| [10. Архитектура](../10-архитектура/README.md) | SSR vs CSR, BFF, Module Federation. |

---

## Основной маршрут

### ⚪ Стажёр

- [13.1 Зачем performance и Core Web Vitals](./10-intern/13.1-зачем-performance-и-cwv.md)

### 🟢 Junior

- [13.2 Как браузер рисует страницу](./20-junior/13.2-как-браузер-рисует-страницу.md)
- [13.3 Загрузка ресурсов и resource hints](./20-junior/13.3-загрузка-ресурсов-и-resource-hints.md)
- [13.4 Изображения и медиа](./20-junior/13.4-изображения-и-медиа.md)
- [13.5 Бандл и code splitting](./20-junior/13.5-бандл-и-code-splitting.md)

### 🟡 Middle

- [13.6 LCP и первый экран](./30-middle/13.6-lcp-и-первый-экран.md)
- [13.7 INP и долгие задачи](./30-middle/13.7-inp-и-долгие-задачи.md)
- [13.8 CLS и визуальная стабильность](./30-middle/13.8-cls-и-визуальная-стабильность.md)
- [13.9 Кэширование и service worker](./30-middle/13.9-кэширование-и-service-worker.md)

### 🔵 Senior

- [13.10 Профилирование и измерения](./40-senior/13.10-профилирование-и-измерения.md)
- [13.11 Бюджеты и регрессии](./40-senior/13.11-бюджеты-и-регрессии.md)
- [13.12 Performance как процесс команды](./40-senior/13.12-performance-как-процесс-команды.md)

---

## Ожидания по уровням

| Уровень | Что должен уметь |
|---|---|
| Стажёр | Объяснять, зачем performance во фронте и для кого он. Знать LCP / INP / CLS, их пороги, разницу между lab и field. Не думать, что Lighthouse 100 = «всё хорошо». |
| Junior | Понимать critical rendering path. Уметь подключать resource hints осознанно, делать responsive images, ставить `loading="lazy"` и `font-display: swap`. Делать route-based и component-level splitting, проверять, что tree shaking реально работает. |
| Middle | Разбирать LCP / INP / CLS по фазам и лечить конкретную фазу. Уметь резервировать место под медиа, не давать длинным задачам блокировать main thread, выставлять правильный `Cache-Control` и service worker под задачу. |
| Senior | Профилировать страницу методично, собирать field-метрики через web-vitals, строить дашборд. Ставить performance budget и встраивать его в CI, ловить регрессии до релиза. Выбирать архитектуру (CSR vs SSR vs RSC vs islands) по данным, разговаривать с продактом цифрами. |

---

[← На главную](../README.md)

# 🧪 9. Тестирование

В этом разделе ты разбираешь тестирование фронтенда не как «нудный обязательный обряд для серьёзных проектов», а как реальный инженерный инструмент. Тесты во фронте нужны не ради зелёного значка в CI, а чтобы код можно было менять без страха и чтобы один и тот же баг не возвращался во второй и третий раз.

Маршрут собран по уровням: на нижних — что вообще такое тест, AAA-структура, интуиция «зачем». На верхних — как уложить большой e2e-сьют в pipeline, где лежит граница integration / e2e, как ловить flaky-тесты и где в системе живут contract tests.

> 🚧 🚧 🚧
>
> Раздел собран в маршрут intern → senior. Состав уроков может ещё уточняться: visual regression и interaction tests лежат отдельно ([9.14](./40-senior/9.14-storybook-visual-regression-и-interaction-tests.md)), туда естественно перетекает тестовая сторона дизайн-системы.
>
> 🚧 🚧 🚧

---

## Статус раздела

- Домен: `🟢 Готов`
- Уроки: `🟢 Готовы`
- Задачи: `⚪ В подготовке`
- Материалы: `🟡 Частично готовы`

## С чего начать

- Если тесты для тебя сейчас выглядят как «набор библиотек из чужого README», начни с [9.1 Зачем тесты и пирамида](./10-intern/9.1-зачем-тесты-и-пирамида-тестов.md). Это не про инструменты, это про привычку.
- Если уже пишешь компонентные тесты, но они хрупкие и часто мигают, иди в [9.10 Flaky-тесты и детерминизм](./30-middle/9.10-flaky-тесты-и-детерминизм.md). Скорее всего, дело не в тестах, а в источниках случайности.
- Если задача — спроектировать тестовую стратегию для команды, начинай с [9.13 CI test strategy и contract tests](./40-senior/9.13-ci-test-strategy-и-contract-tests.md).
- Перед этим доменом полезно уверенно пройти [6. UI Frameworks](../06-ui-frameworks/README.md), [7. Infrastructure](../07-infrastructure/README.md) и [8. Static Analysis](../08-static-analysis/README.md). На intern-уровне хватит базы JS и одной знакомой UI-библиотеки.

---

## Как проходить раздел

- Идти по уровням: **Стажёр → Junior → Middle → Senior**.
- На intern фокус простой: что такое тест, зачем он, как он структурирован. Никаких библиотек, только идея и AAA.
- На junior появляется инструмент — Vitest, RTL, user-event, моки, fake timers. Это уже рабочая база, которая закрывает 70% повседневных тестов.
- На middle ты переходишь к интеграционным тестам (MSW), компонентным тестам с factories, coverage как карте, и борьбе с flaky-тестами. Это про дисциплину, не про новые библиотеки.
- На senior — e2e с Playwright, стратегия в CI, contract tests, Storybook + visual regression.
- Между уровнями нет жёсткого разделения. Junior может смотреть в middle, middle — в senior. Это маршрут, не клетки.

---

## Что входит в раздел, а что вынесено в соседние

Тестирование сшито с инфраструктурой, доступностью и performance. Здесь — про сами тесты. Соседние темы — рядом.

| Тема | Что разбираем здесь | Где лежит продолжение |
|---|---|---|
| Vitest, RTL, MSW, Playwright, fake timers, coverage, flaky | Полный маршрут intern → senior внутри `09-тестирование` | Внутри раздела |
| Storybook + visual regression + interaction tests | Тестовая сторона — здесь, в 9.14 | UI-сторона: [6.5.1 Storybook и компонентная разработка](../06-ui-frameworks/30-middle/core/6.5.1-storybook-и-компонентная-разработка.md) |
| CI pipelines, кэш, preview environments | Как тесты живут в CI — здесь, в 9.13 | Сам CI: [7.8 preview environments, cache и release flow](../07-infrastructure/30-middle/core/7.8-preview-environments-cache-и-release-flow.md), [7.10 стратегия поставки](../07-infrastructure/40-senior/delivery/7.10-rollback-feature-flags-canary-и-контейнеры.md) |
| Accessibility assertions, ARIA-state в тестах | Часть RTL-тестов проверяет aria-атрибуты | Полный маршрут — в [12. Доступность](../12-доступность/README.md) |
| Lighthouse CI, Web Vitals тесты | Упоминаются в 9.13 как часть post-merge стадии | [13. Performance](../13-performance/README.md) |
| Планка качества и правила команды | В 9.9 и 9.13 — как командный документ | Общие правила команды: [7.11 стандарты команды](../07-infrastructure/40-senior/team-rules/7.11-стандарты-команды-и-обязательные-проверки.md) |

---

## Связь с соседними разделами

| Раздел | Зачем заглядывать |
|---|---|
| [3. JavaScript](../03-javascript/README.md) | Без `Promise`, async/await и event loop тесты на асинхронность будут магией. |
| [6. UI Frameworks](../06-ui-frameworks/README.md) | RTL и user-event завязаны на React; формы, хуки, состояние — оттуда. |
| [7. Infrastructure](../07-infrastructure/README.md) | Pipeline, кэш, preview environments, deploy gate — это инфраструктура. |
| [8. Static Analysis](../08-static-analysis/README.md) | Линт и форматтер живут в одной CI-цепочке с тестами; их зоны не путаем. |
| [10. Архитектура](../10-архитектура/README.md) | FSD-границы, public API — то, на что часто опираются тестовые fixtures и factories. |
| [12. Доступность](../12-доступность/README.md) | Хорошие RTL-тесты на UI почти автоматически тянут проект к доступному UI. |

---

## Основной маршрут

### ⚪ Стажёр

- [9.1 Зачем тесты и пирамида тестов](./10-intern/9.1-зачем-тесты-и-пирамида-тестов.md)
- [9.2 AAA и структура теста](./10-intern/9.2-aaa-и-структура-теста.md)

### 🟢 Junior

- [9.3 Vitest: первый юнит-тест и базовые matchers](./20-junior/9.3-vitest-первый-тест-и-базовые-matchers.md)
- [9.4 React Testing Library и user-event](./20-junior/9.4-react-testing-library-и-user-event.md)
- [9.5 Моки в Vitest: vi.fn, vi.spyOn, vi.mock](./20-junior/9.5-моки-в-vitest.md)
- [9.6 Асинхронность и fake timers](./20-junior/9.6-асинхронность-и-fake-timers.md)

### 🟡 Middle

- [9.7 Интеграционные тесты и MSW](./30-middle/9.7-интеграционные-тесты-и-msw.md)
- [9.8 Компонентные тесты, fixtures и test data builders](./30-middle/9.8-компонентные-тесты-fixtures-и-test-data-builders.md)
- [9.9 Покрытие, проверки в тестах и планка качества](./30-middle/9.9-покрытие-проверки-в-тестах-и-планка-качества.md)
- [9.10 Flaky-тесты и детерминизм](./30-middle/9.10-flaky-тесты-и-детерминизм.md)

### 🔵 Senior

- [9.11 Playwright: основы и проектирование e2e-теста](./40-senior/9.11-playwright-основы-и-проектирование-e2e-теста.md)
- [9.12 E2E стратегия: parallel, retries, trace, cross-browser](./40-senior/9.12-e2e-стратегия-parallel-retries-trace-и-cross-browser.md)
- [9.13 CI test strategy и contract tests](./40-senior/9.13-ci-test-strategy-и-contract-tests.md)
- [9.14 Storybook, visual regression и interaction tests](./40-senior/9.14-storybook-visual-regression-и-interaction-tests.md)

---

## Ожидания по уровням

| Уровень | Что должен уметь |
|---|---|
| Стажёр | Объяснять, зачем нужны тесты, чем unit отличается от integration и e2e. Читать AAA-структуру теста. Понимать, что хороший тест проверяет поведение, а не реализацию. |
| Junior | Самостоятельно настраивать Vitest и RTL в проекте, писать unit и базовые компонентные тесты, выбирать matcher под намерение, мокать сетевую границу через `vi.spyOn`, управлять временем через fake timers без зависаний. |
| Middle | Писать интеграционные тесты с MSW по сценариям success/error/empty/slow, организовывать тестовые данные через factories, тестировать кастомные хуки через `renderHook`, видеть и устранять источники флака, формулировать командную планку качества. |
| Senior | Проектировать e2e-стратегию для проекта: что и где запускать, как балансировать workers/shards/retries, читать trace для post-mortem. Раскладывать пирамиду по pre-merge / post-merge / nightly. Понимать роль contract tests и schema validation в защите фронт-бэк связки. |

---

[← На главную](../README.md)

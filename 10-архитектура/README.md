# 🏗 10. Архитектура

В этом разделе ты разбираешь архитектуру frontend-приложений: от умения читать чужой проект до проектирования слоёв, границ и систем, которые устойчиво растут под нагрузкой изменений.

Архитектура — это не про красивые схемы. Это про то, чтобы через год код можно было развивать, а не сносить.

## Статус раздела

- Домен: `🟢 Готов`
- Уроки: `🟢 Готовы`
- Задачи: `⚪ В подготовке`
- Материалы: `⚪ В подготовке`

## С чего начать

Не заходи в этот раздел слишком рано. Сначала нужна уверенная база по [JavaScript](../03-javascript/README.md), [TypeScript](../05-typescript/README.md), [UI Frameworks](../06-ui-frameworks/README.md) и [Infrastructure](../07-infrastructure/README.md).

Если ты стажёр — начни с 10.1 и 10.2. Если уже пишешь рабочий код — прыгай на middle-уровень.

## Как проходить раздел

Уроки выстроены последовательно внутри уровня, но не обязательно строго по порядку между уровнями. Если ты уже знаком с FSD — можно начать с 10.5 и дальше. Если нет — лучше по порядку.

## Связь с соседними разделами

| Раздел | Связь |
| --- | --- |
| [05 TypeScript](../05-typescript/README.md) | Интерфейсы, дженерики и типы — основа всех паттернов |
| [06 UI Frameworks](../06-ui-frameworks/README.md) | React-компоненты реализуют архитектурные решения |
| [07 Infrastructure](../07-infrastructure/README.md) | Сборка, monorepo, модули — инфраструктура под архитектуру |
| [09 Тестирование](../09-тестирование/README.md) | Тестируемость — критерий хорошей архитектуры |

---

## Маршрут по уровням

### ⚪ Intern

- [10.1 Как читать архитектуру проекта](./10-intern/10.1-как-читать-архитектуру-проекта.md)

### 🟡 Junior

- [10.2 SOLID на практике](./20-junior/10.2-solid-на-практике.md)

### 🟢 Middle

- [10.3 FSD: слои, слайсы, сегменты и Public API](./30-middle/10.3-fsd-слои-слайсы-сегменты-и-public-api.md)
- [10.4 UI-границы: shared, dumb components, compound components и hooks](./30-middle/10.4-ui-границы-shared-dumb-components-compound-components-и-hooks.md)
- [10.5 Clean Architecture во frontend](./30-middle/10.5-clean-architecture-во-frontend.md)
- [10.5.1 GRASP и распределение ответственности](./30-middle/10.5.1-grasp-и-распределение-ответственности.md)
- [10.6 Flux и паттерны потока данных](./30-middle/10.6-flux-и-паттерны-потока-данных.md)
- [10.7 BFF и DTO mapping](./30-middle/10.7-bff-и-dto-mapping.md)

### 🔵 Senior

- [10.8 Composition root, DI, ports/adapters и ACL](./40-senior/10.8-composition-root-dependency-inversion-ports-adapters-и-anti-corruption-layer.md)
- [10.9 DDD и ubiquitous language во frontend](./40-senior/10.9-ddd-и-ubiquitous-language-во-frontend.md)
- [10.10 Module Federation](./40-senior/10.10-module-federation.md)
- [10.11 Постепенная миграция legacy-архитектуры](./40-senior/10.11-постепенная-миграция-legacy-архитектуры.md)
- [10.12 Критерии архитектурного качества и design review команды](./40-senior/10.12-критерии-архитектурного-качества-и-design-review-команды.md)

---

## Ожидания по уровням

| Уровень | Что должен уметь |
| --- | --- |
| **Intern** | Читать структуру незнакомого проекта, понимать, куда добавить код, не нарушив структуру |
| **Junior** | Знать принципы SOLID и применять их при написании компонентов и хуков |
| **Middle** | Работать с FSD, Clean Architecture и Flux; понимать, где граница между UI и бизнес-логикой; уметь маппить DTO |
| **Senior** | Проектировать слои и границы системы; работать с DDD, Module Federation, migration strategy; проводить архитектурный review |

---

[← На главную](../README.md)

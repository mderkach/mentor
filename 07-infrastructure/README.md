# 🛠 7. Infrastructure

Представь, что ты забрал проект, поставил зависимости, а сборка упала. У коллеги тот же коммит работает. С чего начнёшь проверку?

В [общей части про окружение](./00-zero/core/0.0.1-рабочее-окружение-frontend-проекта.md) разберись, какие условия нужно сравнить. Затем открой [урок про Node.js и менеджеры пакетов](./00-zero/node-package-manager/0.0.1-nodejs-и-package-manager.md) и проверь версии у себя.

---

## Статус раздела

- Домен: `✅ Готов`
- Уроки: `✅ Готовы`
- Задачи: `⚪ В подготовке`
- Материалы: `🟡 Частично готовы`

## С чего начать

- Если при установке изменился lockfile, начни с [7.1 про версии и зависимости](./10-intern/core/7.1-package-json-scripts-и-lockfile-как-контракт-проекта.md). Затем [воспроизведи ошибку установки](./10-intern/package-manager/7.1-package-json-scripts-и-lockfile.md) в учебной папке.
- Если нужно отправить первую правку, разбери [что стоит включать в коммит](./10-intern/core/7.2-история-изменений-и-инженерная-дисциплина.md) и пройди [первый цикл работы с Git](./10-intern/vcs/7.2-vcs-git-базовый-цикл-изменений.md).
- Дальше номера иногда совпадают. [7.3 про обновление пакетов](./20-junior/package-manager/7.3-semver-и-обновления-без-хаоса.md) продолжает тему зависимостей. [7.3 про ветки и слияние](./20-junior/vcs/7.3-vcs-git-ветвление-merge-rebase-и-cherry-pick.md) продолжает Git.

---

## Как проходить раздел

Выбери одну задачу. В общей части (`core`) реши, что должно получиться и чем придётся заплатить за выбранный подход. Затем в маршруте по инструментам проверь своё решение. Например, если цель — воспроизвести сборку, попробуй специально рассогласовать версии и убедись, что установка остановилась до запуска сборщика.

---

## Связь с соседними разделами

| Раздел | Зачем заглядывать |
|---|---|
| [08 Static analysis](../08-static-analysis/README.md) | линтеры, форматтеры, hooks и линтинг с учётом типов — это часть твоей CI-цепочки. |
| [09 Тестирование](../09-тестирование/README.md) | тесты живут в pipeline вместе с lint и build; стратегия тестов — часть инфраструктурной. |
| [11 Безопасность](../11-безопасность/README.md) | политика зависимостей, SRI, цепочка поставок зависимостей — это инфраструктурная история, не только безопасность. |
| [13 Performance](../13-performance/README.md) | bundle budget, code splitting и source maps — половина перформанса делается на сборке. |

---

## Структура папок

```text
07-infrastructure/
  00-zero/
    core/                       — общая инженерная модель окружения
    node-package-manager/       — конкретные инструменты: Node, corepack, version manager
  10-intern/
    core/                       — контракт проекта: package.json, scripts, lockfile, история изменений
    package-manager/            — npm/pnpm/yarn на практике
    vcs/                        — базовый Git-цикл
  20-junior/
    core/                       — управление зависимостями, сборка, обязательные проверки
    package-manager/            — semver и обновления
    vcs/                        — ветвление, merge/rebase/cherry-pick
    vite/                       — базовая сборка приложения
    ci/                         — lint/test/build/артефакты в pipeline
  30-middle/
    core/                       — диагностика сборки, monorepo, релизный flow
    build-tools/                — code splitting, source maps, tree shaking, Babel/SWC
    ci-release/                 — кеши, preview-окружения, версионирование
    workspaces-monorepo/        — границы пакетов и dependency graph
  40-senior/
    core/                       — координация на масштабе, стратегия поставки, правила качества
    monorepo-orchestration/     — Nx/Turborepo, affected graph
    delivery/                   — feature flags, canary, rollback, контейнеры
    team-rules/                 — стандарты команды и проверяемые правила
```

---

## Общая часть

### ⚪ Нулевой блок

- [0.0.1 Рабочее окружение frontend-проекта](./00-zero/core/0.0.1-рабочее-окружение-frontend-проекта.md)

### 🟢 Стажёр

- [7.1 `package.json`, scripts и lockfile как контракт проекта](./10-intern/core/7.1-package-json-scripts-и-lockfile-как-контракт-проекта.md)
- [7.2 История изменений, VCS и инженерная дисциплина](./10-intern/core/7.2-история-изменений-и-инженерная-дисциплина.md)

### 🟡 Junior

- [7.3 Управление зависимостями и обновления без хаоса](./20-junior/core/7.3-управление-зависимостями-и-обновления-без-хаоса.md)
- [7.4 Сборка проекта и переменные окружения](./20-junior/core/7.4-build-systems-и-env.md)
- [7.5 CI как цепочка проверок и артефактов](./20-junior/core/7.5-ci-как-pipeline-и-обязательные-проверки.md)

### 🔵 Middle

- [7.6 Code splitting, tree shaking, source maps и разбор проблем сборки](./30-middle/core/7.6-code-splitting-source-maps-и-диагностика-сборки.md)
- [7.7 Workspaces, устройство monorepo и граф зависимостей](./30-middle/core/7.7-workspaces-границы-monorepo-и-dependency-graph.md)
- [7.8 Preview-окружения, кеш и выпуск версий](./30-middle/core/7.8-preview-environments-cache-и-release-flow.md)

### 🟣 Senior / Senior+

- [7.9 Координация сборки и проверок на масштабе команды](./40-senior/core/7.9-orchestration-на-масштабе-команды.md)
- [7.10 Стратегия поставки и безопасность выкладки](./40-senior/core/7.10-стратегия-поставки-и-безопасность-выкладки.md)
- [7.11 Правила качества инфраструктуры команды](./40-senior/core/7.11-правила-качества-инфраструктуры-команды.md)

---

## Маршруты по инструментам

### `Node.js / package manager`

- [0.0.1 Node.js и package manager](./00-zero/node-package-manager/0.0.1-nodejs-и-package-manager.md)
- [7.1 npm / pnpm / yarn: `package.json`, scripts и lockfile](./10-intern/package-manager/7.1-package-json-scripts-и-lockfile.md)
- [7.3 npm / pnpm / yarn: semver и обновления без хаоса](./20-junior/package-manager/7.3-semver-и-обновления-без-хаоса.md)

### `VCS / Git`

- [7.2 VCS / Git: базовый цикл изменений](./10-intern/vcs/7.2-vcs-git-базовый-цикл-изменений.md)
- [7.3 VCS / Git: ветвление, merge, rebase и cherry-pick](./20-junior/vcs/7.3-vcs-git-ветвление-merge-rebase-и-cherry-pick.md)

### `Vite / build tools`

- [7.4 Vite: env и базовая сборка frontend-приложения](./20-junior/vite/7.4-vite-env-и-базовая-сборка-frontend-приложения.md)
- [7.6 Build tools: code splitting, source maps и разбор проблем сборки](./30-middle/build-tools/7.6-code-splitting-source-maps-и-разбор-проблем-сборки.md)

### `CI / release`

- [7.5 CI: lint, test, build и артефакты](./20-junior/ci/7.5-ci-lint-test-build-и-артефакты.md)
- [7.8 CI / hosting: cache, preview environments и release flow](./30-middle/ci-release/7.8-ci-cache-preview-environments-и-release-flow.md)

### `Workspaces / monorepo`

- [7.7 Workspaces: пакетные границы и dependency graph](./30-middle/workspaces-monorepo/7.7-workspaces-и-dependency-graph.md)
- [7.9 Nx / Turborepo: orchestration и affected graph](./40-senior/monorepo-orchestration/7.9-nx-turborepo-и-affected-graph.md)

### `Delivery`

- [7.10 Delivery: rollback, feature flags, canary и контейнеры](./40-senior/delivery/7.10-rollback-feature-flags-canary-и-контейнеры.md)

### `Team rules`

- [7.11 Стандарты команды: правила, проверки и зоны ответственности](./40-senior/team-rules/7.11-стандарты-команды-и-обязательные-проверки.md)

---

## Ожидания по уровням

| Уровень | Что должен уметь |
|---|---|
| Нулевой блок | Поднять воспроизводимое окружение и понимать, где заканчивается локальная магия и начинается рабочий контракт проекта. |
| Стажёр | Читать `package.json`, понимать, что такое VCS, держать базовый Git-цикл и настраивать репозиторий без слепого копипаста конфигов. |
| Junior | Объяснять ветвление, merge/rebase/cherry-pick, цепочку сборки, управление зависимостями и обязательные проверки без привязки к одному инструменту. |
| Middle | Разбираться в диагностике сборки, workspaces, кеше и выпуске версий как в инженерных системах — и отдельно как в конкретных наборах инструментов. |
| Senior / Senior+ | Проектировать координацию сборки, выпуск и правила команды так, чтобы общая модель и инструментальная реализация не смешивались, а правила реально работали, а не висели в README. |

---

[← На главную](../README.md)

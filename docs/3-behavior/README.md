# Lab 3 — Behavior

## Діаграма послідовності: UC1 — Подати заявку на ремонт

<!-- Replace the title with the number and the name of YOUR main use case — the one you specified in Lab 1. -->

```mermaid
sequenceDiagram
    actor Customer
    participant Web as Вебзастосунок
    participant API
    participant DB as База даних

    Customer->>Web: подає заявку на ремонт
    Web->>API: POST /repair-requests
    API->>DB: перевіряє дані клієнта та комп'ютера
    DB-->>API: повертає дані клієнта та комп'ютера
    API->>API: перевіряє опис несправності

    alt опис несправності відсутній (4a)
        API-->>Web: 400 Bad Request, відсутній опис несправності
        Web-->>Customer: показує помилку перевірки даних
    else дані заявки правильні
        API->>DB: зберігає заявку зі статусом Created
        DB-->>API: повертає збережену заявку
        API-->>Web: 201 Created, повертає створену заявку
        Web-->>Customer: показує створену заявку
    end
```

### Відповідність сценарію використання

| Сценарій використання | Відповідні повідомлення на діаграмі |
|---|---|
| Кроки 1–3: клієнт починає подання заявки та вводить дані комп'ютера й опис несправності | `подає заявку на ремонт`, `POST /repair-requests` |
| Крок 4: система перевіряє введені дані | `перевіряє дані клієнта та комп'ютера`, `перевіряє опис несправності` |
| Крок 5: система створює заявку зі статусом `Created` | `зберігає заявку зі статусом Created` |
| Крок 6: система підтверджує успішне створення заявки | `201 Created`, `показує створену заявку` |
| Альтернативний сценарій 4а: опис несправності відсутній | Перша гілка `alt`: `400 Bad Request`, `показує помилку перевірки даних` |

## Діаграма станів: RepairRequest

```mermaid
stateDiagram-v2
    direction LR

    [*] --> Created : submitRequest

    Created --> Accepted : accept [технік може взяти заявку] / призначити техніка
    Created --> Cancelled : cancel

    Accepted --> InProgress : startRepair
    Accepted --> Cancelled : cancel

    InProgress --> Completed : completeRepair

    Completed --> [*]
    Cancelled --> [*]
```

Стани відповідають значенням переліку `RepairRequestStatus` у [діаграмі класів](../2-structure/README.md).


## Таблиця станів і подій

Кожна комірка показує результат події для відповідного стану: **→ State** — перехід до іншого стану, **reject** — подію відхилено, стан не змінюється, **ignore** — подію проігноровано без помилки, **n/a** — подія неможлива в цьому стані.

| Стан \ Подія | `accept` | `cancel` | `startRepair` | `completeRepair` |
|---|---|---|---|---|
| **Created** | → `Accepted`, якщо технік може взяти заявку; інакше reject | → `Cancelled` | reject | reject |
| **Accepted** | reject | → `Cancelled` | → `InProgress` | reject |
| **InProgress** | reject | reject | reject | → `Completed` |
| **Completed** | reject | reject | reject | reject |
| **Cancelled** | reject | reject | reject | reject |


## Знахідки

| № | Комірка | Що показала таблиця | Рішення |
|---|---|---|---|
| **F1** | `Cancelled × accept` | Технік може спробувати прийняти заявку, яку клієнт уже скасував. | Відхиляти таку дію (`reject`). Перед прийняттям перевіряти поточний статус заявки. Діаграма вже не дозволяє перехід із `Cancelled` до `Accepted`, тому змінювати її не потрібно. |

## Тести, що випливають із моделі

| Тест | Події | Очікуваний результат | Що перевіряє |
|---|---|---|---|
| TC1 | `accept` → `startRepair` → `completeRepair` | Заявка переходить `Created` → `Accepted` → `InProgress` → `Completed`. | Основний шлях ремонту. |
| TC2 | `cancel` → `accept` | Після переходу в `Cancelled` подія `accept` відхиляється, стан залишається `Cancelled`. | Заборону прийняття скасованої заявки. |

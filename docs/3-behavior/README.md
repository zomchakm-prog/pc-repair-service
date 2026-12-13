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

## State-event table

Every state meets every event. A cell says what happens: **→ State** (a transition), **reject** (the user gets an
error, nothing changes), **ignore** (nothing changes, no error) or **n/a** (the event cannot occur in this state).
No cell stays empty.

| State \ Event | eventOne | eventTwo | eventThree |
|---|---|---|---|
| **StateOne** | → StateTwo, if the guard holds; else reject | → StateFour | _TODO_ |
| **StateTwo** | _TODO_ | _TODO_ | → StateThree |
| **StateThree** | _TODO_ | _TODO_ | _TODO_ |
| **StateFour** | _TODO_ | _TODO_ | _TODO_ |

## Findings

| # | Cell | What the table showed | Decision |
|---|---|---|---|
| **F1** | _TODO: State × event_ | _TODO: what you had not thought about_ | _TODO: what you decided, and what you changed in the diagram_ |

## Tests that follow from the model (optional now — you automate at least one in Lab 5)

| Test | Events | Expected | Covers |
|---|---|---|---|
| TC1 | _TODO_ | _TODO_ | the main path |
| TC2 | _TODO_ | _TODO_ | a "reject" cell |

# PC Repair Service

PC Repair Service — це система для керування заявками на ремонт комп’ютерної техніки. Клієнти використовують її для створення заявок, опису несправностей та відстеження статусу ремонту. Техніки переглядають заявки, приймають їх у роботу та оновлюють інформацію про виконання ремонту. Зараз цей процес часто організовують через телефонні дзвінки або повідомлення, через що заявки можуть губитися, інформація плутатися, а клієнти не знати поточного статусу ремонту.

| | |
|---|---|
| **Author** | Максим Зомчак, [назва групи] |
| **Roles** | Клієнт (Customer), Технік (Technician) |
| **Main use case** | Створення заявки на ремонт (Submit Repair Request) |
| **Entity with a life cycle** | RepairRequest (Заявка на ремонт): Created → Accepted → InProgress → Completed або Cancelled |
| **External system** | SMS Service (Сервіс SMS-повідомлень) |

## Labs

| Lab | What is in it | Page |
|---|---|---|
| 1 — Requirements | use case diagram; the specification of one use case | [docs/1-requirements](docs/1-requirements/README.md) |
| 2 — Structure and data | class diagram; ERD; how one maps to the other | [docs/2-structure](docs/2-structure/README.md) |
| 3 — Behavior | one sequence diagram; one state machine with its state-event table | [docs/3-behavior](docs/3-behavior/README.md) |
| 4 — Architecture | C4 model: system context and container views; one decision record | [docs/4-architecture](docs/4-architecture/README.md) |
| 5 — Build and check | the code of the main use case, and the code compared with the models | [docs/5-build](docs/5-build/README.md) |

How AI was used: [docs/ai-log.md](docs/ai-log.md).

## Business rules

Правила предметної області, яких система повинна дотримуватися незалежно від того, хто нею користується.

| # | Rule |
|---|---|
| BR-1 | Клієнт повинен вказати опис несправності під час створення заявки на ремонт. |
| BR-2 | Лише технік може прийняти заявку на ремонт і змінити її статус на InProgress. |

<!-- Everything marked TODO is yours to replace. When a lab is finished, no TODO is left on its page. -->

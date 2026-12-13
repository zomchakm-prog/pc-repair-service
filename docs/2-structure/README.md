
# Lab 2 — Structure and data

## Class diagram (domain model)

```mermaid
classDiagram
    direction LR

    class Customer {
        name
        email
        phone
    }

    class Technician {
        name
        email
        phone
    }

    class Computer {
        manufacturer
        model
        serialNumber
    }

    class RepairRequest {
        description
        createdAt
        status : RepairRequestStatus
    }

    class RepairService {
        name
        description
        price
    }

    class RepairRequestStatus {
        <<enumeration>>
        Created
        Accepted
        InProgress
        Completed
        Cancelled
    }

    Customer "1" -- "0..*" RepairRequest : submits
    Computer "1" -- "0..*" RepairRequest : is repaired in
    Technician "0..1" -- "0..*" RepairRequest : handles
    RepairRequest "0..*" -- "0..*" RepairService : includes

    RepairRequest ..> RepairRequestStatus
```

### How to read it

- Один клієнт може подати нуль або багато заявок. Кожна заявка належить рівно одному клієнту.
- Один комп'ютер може мати нуль або багато заявок протягом часу. Кожна заявка стосується рівно одного комп'ютера.
- Один технік може виконувати багато заявок. Кожна заявка може бути ще не призначена техніку або мати одного призначеного техніка.
- Одна заявка може містити декілька послуг. Одна послуга може використовуватися в багатьох заявках.

**A rule that the diagram cannot show:**

Технік може прийняти лише заявку зі статусом `Created`. Після прийняття заявки її статус змінюється на `Accepted`.

## ERD

```mermaid
erDiagram
    customers ||--o{ repair_requests : подають
    computers ||--o{ repair_requests : стосуються
    technicians o|--o{ repair_requests : виконують
    repair_requests ||--o{ repair_request_services : містять
    repair_services ||--o{ repair_request_services : використовуються_у

    customers {
        integer id PK
        text name
        text email UK
        text phone
    }

    technicians {
        integer id PK
        text name
        text email UK
        text phone
    }

    computers {
        integer id PK
        text manufacturer
        text model
        text serial_number UK
    }

    repair_requests {
        integer id PK
        integer customer_id FK
        integer computer_id FK
        integer technician_id FK
        text description
        timestamp created_at
        text status
    }

    repair_services {
        integer id PK
        text name
        text description
        decimal price
    }

    repair_request_services {
        integer repair_request_id PK, FK
        integer repair_service_id PK, FK
    }
```

### Explanation of the ERD

- Кожен клас перетворено на окрему таблицю з первинним ключем `id`.
- Зв'язки один-до-багатьох реалізовано за допомогою зовнішніх ключів.
- Для зв'язку багато-до-багатьох між заявками та послугами створено проміжну таблицю `repair_request_services`.
- Поле `technician_id` може бути порожнім, оскільки нова заявка спочатку не має призначеного техніка.
- Статус заявки зберігається в колонці `status` як текстове значення з переліку `RepairRequestStatus`.

## From the class diagram to the ERD

| In the class diagram | In the ERD | Rule used |
|---|---|---|
| class `Customer` | table `customers` | Клас перетворюється на таблицю з первинним ключем. |
| class `Technician` | table `technicians` | Клас перетворюється на таблицю з первинним ключем. |
| class `Computer` | table `computers` | Атрибути класу стають колонками таблиці. |
| class `RepairRequest` | table `repair_requests` | Атрибути класу стають колонками, а зв'язки реалізуються зовнішніми ключами. |
| class `RepairService` | table `repair_services` | Клас перетворюється на таблицю з первинним ключем. |
| class `RepairRequestStatus` | column `status` in `repair_requests` | Перелік станів зберігається як текстове значення. |
| `Customer "1" -- "0..*" RepairRequest` | `repair_requests.customer_id` FK | Один-до-багатьох: зовнішній ключ розташовується на стороні багатьох. |
| `Computer "1" -- "0..*" RepairRequest` | `repair_requests.computer_id` FK | Один-до-багатьох: зовнішній ключ розташовується на стороні багатьох. |
| `Technician "0..1" -- "0..*" RepairRequest` | `repair_requests.technician_id` FK | Зовнішній ключ може бути порожнім, якщо технік ще не призначений. |
| `RepairRequest "0..*" -- "0..*" RepairService` | table `repair_request_services` | Багато-до-багатьох: створюється проміжна таблиця з двома зовнішніми ключами, які разом утворюють первинний ключ. |

**A rule the ERD cannot express — and where it will be enforced:**

- Технік може прийняти лише заявку зі статусом `Created`. Це правило перевіряється в програмній логіці системи під час прийняття заявки. Первинні та зовнішні ключі не можуть самостійно перевірити правильність переходу між статусами.

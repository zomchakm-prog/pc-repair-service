# Lab 3 — Behavior

## Sequence diagram: UC1 Submit Repair Request

<!-- Replace the title with the number and the name of YOUR main use case — the one you specified in Lab 1. -->

```mermaid
sequenceDiagram
    actor Customer
    participant Web as Web App
    participant API
    participant DB as Database

    Customer->>Web: submit repair request
    Web->>API: POST /repair-requests
    API->>DB: check customer and computer data
    DB-->>API: customer and computer data
    API->>API: validate fault description

    alt fault description is missing (4a)
        API-->>Web: 400 Bad Request, missing description
        Web-->>Customer: show validation error
    else request data is valid
        API->>DB: insert repair request with status Created
        DB-->>API: saved repair request
        API-->>Web: 201 Created, with the repair request
        Web-->>Customer: show created repair request
    end
```

### How it follows the use case

| Use case | In the diagram |
|---|---|
| Steps 1–3: customer starts submitting a request and enters computer information and fault description | `submit repair request`, `POST /repair-requests` |
| Step 4: system validates the entered data | `check customer and computer data`, `validate fault description` |
| Step 5: system creates the repair request with status `Created` | `insert repair request with status Created` |
| Step 6: system confirms successful creation | `201 Created`, `show created repair request` |
| Extension 4a: fault description is missing | First branch of `alt`: `400 Bad Request`, `show validation error`

## State machine: SecondClass

<!-- Replace SecondClass with the name of YOUR entity with a life cycle. -->

```mermaid
stateDiagram-v2
    direction LR
    [*] --> StateOne : create
    StateOne --> StateTwo : eventOne [guard] / effect
    StateOne --> StateFour : eventTwo
    StateTwo --> StateThree : eventThree
    StateThree --> [*]
    StateFour --> [*]
```

The states are the values of the enumeration in the [class diagram](../2-structure/README.md).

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

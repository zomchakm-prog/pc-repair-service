TRANSITIONS = {
    "Created": {
        "accept": "Accepted",
        "cancel": "Cancelled",
    },
    "Accepted": {
        "startRepair": "InProgress",
        "cancel": "Cancelled",
    },
    "InProgress": {
        "completeRepair": "Completed",
    },
    "Completed": {},
    "Cancelled": {},
}


def transition(current_state, event):
    next_state = TRANSITIONS.get(current_state, {}).get(event)

    if next_state is None:
        raise ValueError(
            f"Перехід '{event}' зі стану '{current_state}' заборонений."
        )

    return next_state
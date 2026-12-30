from datetime import date

from services.gym_planner import (
    GYM_TIME,
    is_auto_gym_day,
)


GYM_ENABLED = False


async def get_recurring_events(
    day: date,
) -> list[dict]:
    events = []

    if GYM_ENABLED and await is_auto_gym_day(day):
        events.append(
            {
                "time": GYM_TIME,
                "title": "Зал",
                "category": "Зал",
                "emoji": "🏋️",
                "kind": "event",
            }
        )

    return events

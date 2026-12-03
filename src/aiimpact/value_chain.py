"""Porter's value chain (Michael E. Porter, *Competitive Advantage*, 1985).

Five primary activities and four support activities. Analyses in this project
should map AI impacts onto these activities.
"""

from dataclasses import dataclass
from enum import StrEnum


class ActivityType(StrEnum):
    PRIMARY = "primary"
    SUPPORT = "support"


@dataclass(frozen=True)
class Activity:
    key: str
    name: str
    type: ActivityType
    description: str


ACTIVITIES: tuple[Activity, ...] = (
    Activity(
        "inbound_logistics",
        "Inbound logistics",
        ActivityType.PRIMARY,
        "Receiving, storing and distributing inputs.",
    ),
    Activity(
        "operations",
        "Operations",
        ActivityType.PRIMARY,
        "Transforming inputs into the final product or service.",
    ),
    Activity(
        "outbound_logistics",
        "Outbound logistics",
        ActivityType.PRIMARY,
        "Collecting, storing and distributing the product to buyers.",
    ),
    Activity(
        "marketing_and_sales",
        "Marketing and sales",
        ActivityType.PRIMARY,
        "Getting buyers to purchase and making it possible for them to do so.",
    ),
    Activity(
        "service",
        "Service",
        ActivityType.PRIMARY,
        "Maintaining or enhancing the product's value after sale.",
    ),
    Activity(
        "firm_infrastructure",
        "Firm infrastructure",
        ActivityType.SUPPORT,
        "General management, planning, finance, accounting, legal, quality management.",
    ),
    Activity(
        "human_resource_management",
        "Human resource management",
        ActivityType.SUPPORT,
        "Recruiting, hiring, training, developing and compensating people.",
    ),
    Activity(
        "technology_development",
        "Technology development",
        ActivityType.SUPPORT,
        "Know-how, procedures and technology used to improve products and processes.",
    ),
    Activity(
        "procurement",
        "Procurement",
        ActivityType.SUPPORT,
        "Purchasing the inputs used across the value chain.",
    ),
)

_BY_KEY = {a.key: a for a in ACTIVITIES}


def get_activity(key: str) -> Activity:
    """Return the activity with the given key, or raise KeyError."""
    return _BY_KEY[key]


def activities_by_type(activity_type: ActivityType) -> tuple[Activity, ...]:
    return tuple(a for a in ACTIVITIES if a.type is activity_type)

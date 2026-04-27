from dataclasses import dataclass
from typing import List, Optional


@dataclass(frozen=True)
class Restaurant:
    slug: str
    name: str
    channel_url: str
    manager_username: str
    booking_url: str


RESTAURANTS = {
    "brussels": Restaurant(
        slug="brussels",
        name="Pub Brussels",
        channel_url="https://t.me/pubbrussels",
        manager_username="Bruxelles_pub",
        booking_url="https://project14176199.tilda.ws/bruxellesspb#openReMarkedWidget",
    ),
}


def get_restaurant(slug: str) -> Optional[Restaurant]:
    return RESTAURANTS.get(slug.lower())


def list_restaurants() -> List[Restaurant]:
    return sorted(RESTAURANTS.values(), key=lambda item: item.name.lower())

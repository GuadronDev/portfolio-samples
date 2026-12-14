from dataclasses import dataclass
import json
from typing import Iterable

@dataclass(frozen=True)
class Brief:
    region: str
    max_price: int
    min_bedrooms: int

@dataclass(frozen=True)
class Listing:
    id: str
    region: str
    price: int
    bedrooms: int
    owned: bool = True
    available: bool = True

def shortlist(brief: Brief, inventory: Iterable[Listing]) -> dict:
    # Monetary amounts are whole units in one currency for this example.
    region = brief.region.strip().casefold()
    if not region or type(brief.max_price) is not int or brief.max_price <= 0:
        raise ValueError("a region and positive integer budget are required")
    if type(brief.min_bedrooms) is not int or brief.min_bedrooms < 0:
        raise ValueError("minimum bedrooms must be a nonnegative integer")
    eligible = (
        record for record in inventory
        if record.available and record.region.strip().casefold() == region
        and 0 < record.price <= brief.max_price
        and record.bedrooms >= brief.min_bedrooms
    )
    records = sorted(eligible, key=lambda x: (not x.owned, x.price, x.id))
    return {"status": "review_required", "listing_ids": [x.id for x in records]}

if __name__ == "__main__":
    brief = Brief("Demo North", 220_000, 3)
    inventory = [
        Listing("owned-01", "Demo North", 205_000, 3),
        Listing("partner-01", "Demo North", 190_000, 3, owned=False),
        Listing("unavailable-01", "Demo North", 175_000, 3, available=False),
    ]
    print(json.dumps(shortlist(brief, inventory), indent=2))

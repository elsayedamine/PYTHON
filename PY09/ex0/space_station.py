from pydantic import BaseModel, Field, ValidationError
from datetime import datetime


class SpaceStation(BaseModel):
    station_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=1, max_length=50)
    crew_size: int = Field(gt=0, lt=21)
    power_level: float = Field(ge=0.0, le=100.0)
    oxygen_level: float = Field(ge=0.0, le=100.0)
    last_maintenance: datetime
    is_operational: bool = True
    notes: str | None = Field(default=None, max_length=200)


def main():
    space_station: SpaceStation = SpaceStation(
        station_id="stat0123",
        name="SpaceRock",
        crew_size=15,
        power_level=99.9,
        oxygen_level=83.9,
        last_maintenance="2020-10-10T13:37:42",
        notes="Good Luck!"
    )
    print("Space Station Data Validation")

    print("============================================")
    print("Valid station created:")
    print(f"Station ID: {space_station.station_id}")
    print(f"Name: {space_station.name}")
    print(f"Crew Size: {space_station.crew_size}")
    print(f"Power Level: {space_station.power_level}")
    print(f"Oxygen Level: {space_station.oxygen_level}")
    print(f"Last Maintenance: {space_station.last_maintenance}")
    print(f"Status: {space_station.is_operational}")
    print(f"Notes: {space_station.notes}")

    print("============================================")
    print("Expected Validation error:")
    try:
        space_station: SpaceStation = SpaceStation(
                station_id="station0123",
                name="SpaceRock",
                crew_size=10000,
                power_level=99.9,
                oxygen_level=83.9,
                last_maintenance="202010-10T13:37:42",
                notes=42
            )
    except ValidationError as v:
        for e in v.errors():
            print(f"{e['loc'][0]}: {e['msg']}")


if __name__ == "__main__":
    main()

from pydantic import model_validator, BaseModel, Field, ValidationError
from enum import Enum
from datetime import datetime
from typing import List


class Rank(Enum):
    cadet = "cadet"
    officer = "officer"
    lieutenant = "lieutenant"
    captain = "captain"
    commander = "commander"


class CrewMember(BaseModel):
    member_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=2, max_length=50)
    rank: Rank
    age: int = Field(ge=18, le=80)
    specialization: str = Field(min_length=3, max_length=30)
    years_experience: int = Field(ge=0, le=50)
    is_active: bool = True


class SpaceMission(BaseModel):
    mission_id: str = Field(min_length=5, max_length=15)
    mission_name: str = Field(min_length=3, max_length=100)
    destination: str = Field(min_length=3, max_length=50)
    launch_date: datetime
    duration_days: int = Field(gt=0, le=3650)
    crew: List[CrewMember] = Field(min_length=1, max_length=12)
    mission_status: str = Field(default="planned")
    budget_millions: float = Field(ge=1.0, le=10000.0)

    @model_validator(mode="after")
    def validate_mission(self):
        if not self.mission_id.startswith("M"):
            raise ValueError("Mission ID must start with 'M'")
        if self.duration_days > 365:
            i: int = 0
            for m in self.crew:
                if m.years_experience >= 5:
                    i = i + 1
            if i < len(self.crew) / 2:
                raise ValueError("Long missions require 50% \
                                 experienced crew (5+ years)")
        if not any(m.rank in (Rank.commander, Rank.captain)
                   for m in self.crew):
            raise ValueError("Mission requires at least one \
                             Commander or Captain")
        for member in self.crew:
            if not member.is_active:
                raise ValueError(f"{member.name} is not active")
        return self


def main():
    print("Space Mission Crew Validation")
    print("=========================================")
    print("Valid mission created:")

    mission = SpaceMission(
        mission_id="M2024_MARS",
        mission_name="Mars Colony Establishment",
        destination="Mars",
        launch_date="2027-01-15T10:00:00",
        duration_days=900,
        budget_millions=2500.0,
        crew=[
            CrewMember(
                member_id="C001",
                name="Sarah Connor",
                rank=Rank.commander,
                age=38,
                specialization="Mission Command",
                years_experience=12
            ),
            CrewMember(
                member_id="C002",
                name="John Smith",
                rank=Rank.lieutenant,
                age=32,
                specialization="Navigation",
                years_experience=8
            ),
            CrewMember(
                member_id="C003",
                name="Alice Johnson",
                rank=Rank.officer,
                age=29,
                specialization="Engineering",
                years_experience=2
            )
        ]
    )

    print(f"Mission: {mission.mission_name}")
    print(f"ID: {mission.mission_id}")
    print(f"Destination: {mission.destination}")
    print(f"Duration: {mission.duration_days} days")
    print(f"Budget: ${mission.budget_millions}M")
    print(f"Crew size: {len(mission.crew)}")
    print("Crew members:")

    for member in mission.crew:
        print(f"- {member.name} ({member.rank.value}) - \
              {member.specialization}")

    print("=========================================")
    print("Expected validation error:")

    try:
        SpaceMission(
            mission_id="M2024_TEST",
            mission_name="Test Mission",
            destination="Mars",
            launch_date="2027-01-15T10:00:00",
            duration_days=100,
            budget_millions=100.0,
            crew=[
                CrewMember(
                    member_id="C004",
                    name="John Doe",
                    rank=Rank.lieutenant,
                    age=30,
                    specialization="Navigation",
                    years_experience=5
                )
            ]
        )
    except ValidationError as e:
        for error in e.errors():
            print(error["msg"].removeprefix("Value error, "))


if __name__ == "__main__":
    main()

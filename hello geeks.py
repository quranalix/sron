import os
import sys
from dataclasses import dataclass
from enum import Enum


name = "Quran"
print("hi " + name)

age = 37
height = 5.9
is_student = True

print("age:", age)
print("height:", height)
print("is student:", is_student)


class Tone(Enum):
    ENCOURAGING = ("encouraging", "\033[92m")
    INFORMATIONAL = ("neutral / informational", "\033[90m")
    CONSTRUCTIVE = ("constructive criticism", "\033[93m")
    POTENTIALLY_HURTFUL = ("potentially hurtful", "\033[91m")

    @property
    def label(self):
        return self.value[0]

    @property
    def color(self):
        return self.value[1]


@dataclass(frozen=True)
class LanguageEvent:
    entity: str
    phrase: str
    tone: Tone
    impact: int
    continued_after_feedback: bool = False

    def __post_init__(self):
        if not 0 <= self.impact <= 3:
            raise ValueError("impact must be from 0 to 3")


@dataclass(frozen=True)
class PatternSummary:
    observations: int
    potentially_hurtful: int
    highest_reported_impact: int
    continued_after_feedback: int

    @property
    def repeated(self):
        return self.potentially_hurtful >= 2


def summarize_entity(events, entity):
    observed = [event for event in events if event.entity == entity]
    harmful = [
        event
        for event in observed
        if event.tone is Tone.POTENTIALLY_HURTFUL
    ]
    return PatternSummary(
        observations=len(observed),
        potentially_hurtful=len(harmful),
        highest_reported_impact=max(
            (event.impact for event in observed),
            default=0,
        ),
        continued_after_feedback=sum(
            event.continued_after_feedback for event in harmful
        ),
    )


def print_pattern_report(events):
    use_color = sys.stdout.isatty() and "NO_COLOR" not in os.environ
    reset = "\033[0m" if use_color else ""

    for event in events:
        color = event.tone.color if use_color else ""
        print(
            f"{color}[{event.tone.label}] {event.phrase}{reset} "
            f"(reported impact: {event.impact}/3)"
        )

    entities = dict.fromkeys(event.entity for event in events)
    for entity in entities:
        summary = summarize_entity(events, entity)
        repeated = "yes" if summary.repeated else "no"
        print(f"\nObserved pattern for {entity}:")
        print(f"  Recorded interactions: {summary.observations}")
        print(f"  Potentially hurtful: {summary.potentially_hurtful}")
        print(f"  Repeated: {repeated}")
        print(
            "  Continued after feedback: "
            f"{summary.continued_after_feedback}"
        )
        print(
            "  Highest reported impact: "
            f"{summary.highest_reported_impact}/3"
        )
    print("\nThese observations describe recorded behavior, not intent or character.")


example_events = [
    LanguageEvent(
        "Example entity",
        "Thanks for taking the time to explain.",
        Tone.ENCOURAGING,
        0,
    ),
    LanguageEvent(
        "Example entity",
        "I think there is a mistake in this line.",
        Tone.CONSTRUCTIVE,
        0,
    ),
    LanguageEvent(
        "Example entity",
        "That was a stupid question.",
        Tone.POTENTIALLY_HURTFUL,
        2,
    ),
    LanguageEvent(
        "Example entity",
        "Stop asking such dumb questions.",
        Tone.POTENTIALLY_HURTFUL,
        2,
        continued_after_feedback=True,
    ),
]

print("\nLanguage pattern example:")
print_pattern_report(example_events)
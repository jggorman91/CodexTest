"""Function-Based Problem Solving Worksheet Generator.

This tool generates a markdown worksheet and a basic behavior intervention plan
(BIP) aligned with contemporary ABA best practices (function-based treatment,
FCT, antecedent strategies, reinforcement-based consequence plans, and progress
monitoring).
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from pathlib import Path
from typing import List


FUNCTION_STRATEGIES = {
    "attention": {
        "hypothesis": "Behavior is maintained by social attention.",
        "antecedent": [
            "Provide noncontingent attention on a fixed schedule before problem behavior is likely.",
            "Pre-correct expected behavior and prime available attention-seeking alternatives.",
        ],
        "replacement": [
            "Teach Functional Communication Training (FCT) response for attention (e.g., 'Can I have help/talk time?').",
            "Teach tolerance skills while waiting for attention using brief delay training.",
        ],
        "consequence": [
            "Deliver immediate, high-quality attention for replacement behavior.",
            "Minimize attention following problem behavior when safe and feasible; redirect to FCT response.",
        ],
    },
    "escape": {
        "hypothesis": "Behavior is maintained by escape or avoidance of demands.",
        "antecedent": [
            "Modify task difficulty, intersperse easy-hard tasks, and offer predictable breaks.",
            "Use visual schedules and high-probability request sequences before difficult tasks.",
        ],
        "replacement": [
            "Teach FCT break request (e.g., 'Break please') with clear criteria for access.",
            "Teach coping responses (ask for help, request reduced workload, use timer-based persistence).",
        ],
        "consequence": [
            "Provide brief, contingent breaks for appropriate requests.",
            "Continue instructional momentum after unsafe/problem behavior resolves, then prompt replacement.",
        ],
    },
    "tangible": {
        "hypothesis": "Behavior is maintained by access to preferred items/activities.",
        "antecedent": [
            "Use clear rules for item access (first-then, token systems, or visual contingencies).",
            "Schedule frequent opportunities to request preferred items before denial situations.",
        ],
        "replacement": [
            "Teach FCT item request and tolerance for delayed/denied access.",
            "Teach choice-making and waiting routines with graduated delay.",
        ],
        "consequence": [
            "Provide item access contingent on replacement behavior.",
            "Avoid reinforcing problem behavior with immediate tangibles; prompt and reinforce appropriate requests.",
        ],
    },
    "sensory": {
        "hypothesis": "Behavior is automatically maintained (sensory regulation/stimulation).",
        "antecedent": [
            "Embed matched sensory activities and movement opportunities throughout the day.",
            "Modify environment to reduce establishing operations (noise, crowding, deprivation).",
        ],
        "replacement": [
            "Teach self-management and requesting sensory alternatives/tools.",
            "Teach functionally equivalent competing responses that are safe and socially valid.",
        ],
        "consequence": [
            "Reinforce engagement with competing/alternative responses.",
            "Use response interruption/redirection only when needed for safety and pair with teaching.",
        ],
    },
}


@dataclass
class CaseProfile:
    learner_name: str
    target_behavior: str
    context: str
    suspected_function: str
    setting: str
    team_contact: str


@dataclass
class BIPPlan:
    hypothesis: str
    antecedent_strategies: List[str]
    replacement_skills: List[str]
    consequence_strategies: List[str]


def build_plan(profile: CaseProfile) -> BIPPlan:
    function_key = profile.suspected_function.strip().lower()
    if function_key not in FUNCTION_STRATEGIES:
        valid = ", ".join(sorted(FUNCTION_STRATEGIES))
        raise ValueError(f"Unknown function '{profile.suspected_function}'. Use one of: {valid}")

    selected = FUNCTION_STRATEGIES[function_key]
    return BIPPlan(
        hypothesis=selected["hypothesis"],
        antecedent_strategies=selected["antecedent"],
        replacement_skills=selected["replacement"],
        consequence_strategies=selected["consequence"],
    )


def generate_markdown(profile: CaseProfile, plan: BIPPlan) -> str:
    lines = [
        "# Function-Based Problem Solving Worksheet",
        "",
        f"**Date:** {date.today().isoformat()}",
        f"**Learner:** {profile.learner_name}",
        f"**Setting:** {profile.setting}",
        f"**Team Contact:** {profile.team_contact}",
        "",
        "## 1) Define the Target Behavior",
        f"- **Operational Definition:** {profile.target_behavior}",
        f"- **Context/Trigger Notes:** {profile.context}",
        "",
        "## 2) Function Hypothesis",
        f"- **Suspected Function:** {profile.suspected_function.title()}",
        f"- **Hypothesis Statement:** {plan.hypothesis}",
        "",
        "## 3) ABC Data Collection Prompts",
        "- **Antecedent:** What happened immediately before behavior?",
        "- **Behavior:** What exactly occurred (topography, intensity, duration)?",
        "- **Consequence:** What followed immediately after behavior?",
        "- **Pattern Check:** Across incidents, what consequences reliably follow behavior?",
        "",
        "## 4) Basic Function-Based BIP",
        "### Antecedent Prevention Strategies",
    ]

    lines.extend([f"- {item}" for item in plan.antecedent_strategies])
    lines.append("")
    lines.append("### Replacement Skill Instruction")
    lines.extend([f"- {item}" for item in plan.replacement_skills])
    lines.append("")
    lines.append("### Consequence Strategies")
    lines.extend([f"- {item}" for item in plan.consequence_strategies])
    lines.append("")
    lines.extend(
        [
            "## 5) Progress Monitoring",
            "- **Primary Measure:** Frequency, duration, latency, or interval recording (select one).",
            "- **Replacement Skill Measure:** Independent requests / prompted requests.",
            "- **Review Cadence:** Weekly team review with visual trend analysis.",
            "- **Decision Rule:** If no improvement in 2-3 weeks, refine hypothesis and intervention fit.",
            "",
            "## 6) Implementation Integrity",
            "- Staff trained and role-played procedures.",
            "- Fidelity checklist completed at least 1x/week.",
            "- Family/caregiver collaboration plan documented.",
            "",
            "## 7) Safety & Ethics",
            "- Use least-restrictive, reinforcement-first procedures.",
            "- Prioritize dignity, assent, and socially meaningful outcomes.",
            "- Escalation/safety protocol documented for high-risk behavior.",
        ]
    )

    return "\n".join(lines) + "\n"


def prompt(text: str) -> str:
    value = input(text).strip()
    while not value:
        value = input("This field is required. " + text).strip()
    return value


def run_cli() -> int:
    print("Function-Based Problem Solving Worksheet Generator")
    print("Choose suspected function: attention | escape | tangible | sensory")

    profile = CaseProfile(
        learner_name=prompt("Learner name: "),
        target_behavior=prompt("Operationally-defined target behavior: "),
        context=prompt("Context/trigger summary: "),
        suspected_function=prompt("Suspected function: "),
        setting=prompt("Primary setting: "),
        team_contact=prompt("Team contact: "),
    )

    plan = build_plan(profile)
    markdown = generate_markdown(profile, plan)

    output_name = f"worksheet_{profile.learner_name.lower().replace(' ', '_')}.md"
    output_path = Path(output_name)
    output_path.write_text(markdown, encoding="utf-8")
    print(f"\nGenerated worksheet: {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_cli())

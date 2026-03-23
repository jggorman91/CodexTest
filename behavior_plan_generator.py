#!/usr/bin/env python3
"""Behavior Plan Generator for schools.

This script creates an individualized behavior support plan based on student
needs, target behavior, and school context.
"""

from __future__ import annotations

import argparse
import textwrap
from dataclasses import dataclass


@dataclass
class StudentProfile:
    name: str
    grade: str
    strengths: str
    challenges: str
    target_behavior: str
    behavior_goal: str
    setting: str


TIERED_SUPPORTS = {
    "elementary": [
        "Use visual schedules and first-then boards.",
        "Provide behavior-specific praise at least 4 times per period.",
        "Use 2-minute pre-corrections before transitions.",
    ],
    "middle": [
        "Use concise check-in/check-out routines at start and end of day.",
        "Offer structured choice in assignments and seating when possible.",
        "Teach replacement skills through role-play once per week.",
    ],
    "high": [
        "Set weekly mentoring check-ins with a designated staff member.",
        "Use self-monitoring forms with daily reflection prompts.",
        "Offer restorative conversations after incidents.",
    ],
}


def infer_tier(grade: str) -> str:
    grade_clean = grade.strip().lower()
    if grade_clean in {"k", "kindergarten", "1", "2", "3", "4", "5", "elementary"}:
        return "elementary"
    if grade_clean in {"6", "7", "8", "middle"}:
        return "middle"
    return "high"


def generate_plan(student: StudentProfile) -> str:
    tier = infer_tier(student.grade)
    supports = TIERED_SUPPORTS[tier]

    return textwrap.dedent(
        f"""
        BEHAVIOR SUPPORT PLAN
        =====================

        Student: {student.name}
        Grade/Level: {student.grade}
        Primary Setting: {student.setting}

        1) Student Profile
        - Strengths: {student.strengths}
        - Areas of Need: {student.challenges}

        2) Target Behavior
        - Concern: {student.target_behavior}
        - Expected Replacement Behavior: {student.behavior_goal}

        3) Prevention Supports (Tier: {tier.title()})
        - {supports[0]}
        - {supports[1]}
        - {supports[2]}

        4) Teaching Plan
        - Explicitly teach the replacement behavior using "I do, We do, You do" modeling.
        - Practice in the same context where the target behavior usually occurs.
        - Reinforce immediately when the replacement behavior is shown.

        5) Response Plan
        - If target behavior occurs: use brief, neutral redirection and restate expectation.
        - If escalation begins: offer a regulated break in a pre-identified calm space.
        - After incident: complete a restorative reflection and reteach expectation.

        6) Progress Monitoring
        - Track frequency of target behavior daily.
        - Track replacement behavior success rate by class/period.
        - Review data weekly with support team and family communication log.

        7) Team Roles
        - Teacher: implement daily prevention and reinforcement routines.
        - Counselor/Behavior Specialist: coach replacement skills and monitor trends.
        - Family: provide aligned encouragement and feedback at home.

        Plan Review Date: ______________________
        """
    ).strip()


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Generate a school behavior support plan.")
    parser.add_argument("--name", required=True, help="Student name")
    parser.add_argument("--grade", required=True, help="Grade level (e.g., 4, middle, 10)")
    parser.add_argument("--strengths", required=True, help="Student strengths")
    parser.add_argument("--challenges", required=True, help="Behavior challenges or triggers")
    parser.add_argument("--target-behavior", required=True, help="Behavior of concern")
    parser.add_argument("--behavior-goal", required=True, help="Replacement behavior goal")
    parser.add_argument("--setting", default="General education classroom", help="Primary school setting")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    student = StudentProfile(
        name=args.name,
        grade=args.grade,
        strengths=args.strengths,
        challenges=args.challenges,
        target_behavior=args.target_behavior,
        behavior_goal=args.behavior_goal,
        setting=args.setting,
    )
    print(generate_plan(student))


if __name__ == "__main__":
    main()

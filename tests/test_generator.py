from worksheet_generator import CaseProfile, build_plan, generate_markdown


def test_build_plan_attention():
    profile = CaseProfile(
        learner_name="A",
        target_behavior="Calls out loudly during instruction.",
        context="Most often during group work.",
        suspected_function="attention",
        setting="Classroom",
        team_contact="Teacher",
    )
    plan = build_plan(profile)
    assert "attention" in plan.hypothesis.lower()
    assert any("FCT" in item for item in plan.replacement_skills)


def test_generate_markdown_contains_core_sections():
    profile = CaseProfile(
        learner_name="B",
        target_behavior="Drops to floor when tasks begin.",
        context="During independent worksheets.",
        suspected_function="escape",
        setting="School",
        team_contact="BCBA",
    )
    plan = build_plan(profile)
    content = generate_markdown(profile, plan)

    assert "# Function-Based Problem Solving Worksheet" in content
    assert "## 4) Basic Function-Based BIP" in content
    assert "## 5) Progress Monitoring" in content

# Behavior Plan Generator for Schools

This repository includes a lightweight Python CLI that generates a structured behavior support plan for a student.

## Usage

```bash
python3 behavior_plan_generator.py \
  --name "Jordan Lee" \
  --grade "7" \
  --strengths "Strong verbal skills, creative problem-solving" \
  --challenges "Calls out during instruction when frustrated" \
  --target-behavior "Interrupting teacher instruction" \
  --behavior-goal "Raise hand and wait to be called on"
```

The command prints a complete school-ready plan with:
- Student profile
- Target behavior and replacement behavior
- Prevention supports by grade band
- Teaching and response procedures
- Progress monitoring and team roles

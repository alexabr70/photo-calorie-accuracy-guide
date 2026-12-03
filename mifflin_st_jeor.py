"""Mifflin-St Jeor (1990) BMR, TDEE, and honest +-10% daily calorie range."""

from __future__ import annotations

import argparse


def calculate(
    sex: str,
    age: float,
    height_cm: float,
    weight_kg: float,
    activity: float = 1.375,
    goal_mult: float = 1.0,
) -> dict[str, int]:
    bmr_raw = 10.0 * weight_kg + 6.25 * height_cm - 5.0 * age + (5.0 if sex == "male" else -161.0)
    bmr = round(bmr_raw)
    tdee = round(bmr_raw * activity)
    floor = 1500 if sex == "male" else 1200
    target = max(floor, round(tdee * goal_mult))
    return {
        "bmr": bmr,
        "tdee": tdee,
        "target": target,
        "range_low": round(target * 0.9),
        "range_high": round(target * 1.1),
    }


if __name__ == "__main__":
    p = argparse.ArgumentParser(description="Mifflin-St Jeor calorie range calculator")
    p.add_argument("--sex", choices=["male", "female"], required=True)
    p.add_argument("--age", type=float, required=True)
    p.add_argument("--height", type=float, required=True, help="Height in cm")
    p.add_argument("--weight", type=float, required=True, help="Weight in kg")
    p.add_argument("--activity", type=float, default=1.375, help="1.2..1.9")
    p.add_argument("--goal", type=float, default=1.0, help="e.g. 0.85 cut, 1.0 maintain, 1.1 bulk")
    a = p.parse_args()
    res = calculate(a.sex, a.age, a.height, a.weight, a.activity, a.goal)
    print(f"BMR: {res['bmr']} kcal | TDEE: {res['tdee']} kcal | Target: {res['target']} kcal ({res['range_low']}–{res['range_high']} kcal)")

MET_TABLE = {
    # Resistance training — grouped by effort level (Compendium of Physical Activities doesn't assign a distinct MET per individual lift, only by intensity/category, so we use effort-level categories here rather than fabricating false per-exercise precision)
    "resistance_light": 3.5,        # isolation exercises, light machine work
    "resistance_moderate": 4.0,     # dumbbell compound lifts, moderate pace
    "resistance_vigorous": 6.0,     # barbell compound lifts, powerlifting
    "circuit_training": 8.0,        # supersets, minimal rest between sets

    # Bodyweight / calisthenics
    "calisthenics_light": 3.8,      # planks, crunches, core work
    "calisthenics_vigorous": 8.0,   # pull-ups, push-ups, dips at a hard pace

    # Cardio — precisely documented in the Compendium by pace/intensity
    "treadmill_running": 9.8,
    "brisk_walking": 4.3,
    "stationary_cycling": 7.0,
    "rowing_machine": 7.0,
    "elliptical": 5.0,
}

def calculate_calories(activity, weight_kg, duration_minutes):
    met = MET_TABLE.get(activity, 4.0)
    calories = met * weight_kg * (duration_minutes / 60)
    return round(calories, 2)

if __name__ == "__main__":

    result = calculate_calories("resistance_vigorous", weight_kg=75, duration_minutes=45)
    print(f"Vigorous resistance training, 75kg, 45 min: {result} calories")

    result2 = calculate_calories("treadmill_running", weight_kg=64.2, duration_minutes=15)
    print(f"Treadmill running, 64.2kg, 15 min: {result2} calories")

    result3 = calculate_calories("unknown_activity", weight_kg=75, duration_minutes=20)
    print(f"Unknown activity (should use default 4.0 MET): {result3} calories")
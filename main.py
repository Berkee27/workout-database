from database import (
    reset_database,
    add_exercise,
    list_exercises,
    add_workout_log,
    list_workout_logs,
    update_workout_log,
    delete_workout_log,
    get_volume_report,
)


def print_exercises():
    exercises = list_exercises()

    print("\nEXERCISES")
    print("-" * 50)

    for exercise in exercises:
        exercise_id, name, muscle_group = exercise
        print(f"{exercise_id}. {name} | Muscle Group: {muscle_group}")


def print_workout_logs():
    logs = list_workout_logs()

    print("\nWORKOUT LOGS")
    print("-" * 80)

    for log in logs:
        log_id, exercise_name, muscle_group, date, weight, reps, sets, volume = log

        print(
            f"Log ID: {log_id} | "
            f"{exercise_name} ({muscle_group}) | "
            f"Date: {date} | "
            f"{weight} kg x {reps} reps x {sets} sets | "
            f"Volume: {volume}"
        )


def print_volume_report():
    report = get_volume_report()

    print("\nVOLUME REPORT")
    print("-" * 60)

    for row in report:
        exercise_name, muscle_group, total_volume = row
        print(f"{exercise_name} ({muscle_group}) | Total Volume: {total_volume}")


def main():
    reset_database()

    bench_press_id = add_exercise("Bench Press", "Chest")
    lat_pulldown_id = add_exercise("Lat Pulldown", "Back")
    squat_id = add_exercise("Squat", "Legs")

    print_exercises()

    bench_log_id = add_workout_log(
        exercise_id=bench_press_id,
        workout_date="2026-06-20",
        weight=60,
        reps=8,
        sets=3,
    )

    add_workout_log(
        exercise_id=lat_pulldown_id,
        workout_date="2026-06-20",
        weight=55,
        reps=10,
        sets=3,
    )

    squat_log_id = add_workout_log(
        exercise_id=squat_id,
        workout_date="2026-06-20",
        weight=80,
        reps=6,
        sets=4,
    )

    print_workout_logs()

    print("\nUpdating Bench Press log...")
    update_workout_log(
        log_id=bench_log_id,
        weight=65,
        reps=8,
        sets=3,
    )

    print_workout_logs()

    print("\nDeleting Squat log...")
    delete_workout_log(squat_log_id)

    print_workout_logs()

    print_volume_report()


if __name__ == "__main__":
    main()
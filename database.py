import sqlite3


DATABASE_NAME = "workout.db"


def get_connection():
    connection = sqlite3.connect(DATABASE_NAME)
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


def create_tables():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS exercises (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL UNIQUE,
            muscle_group TEXT NOT NULL
        );
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS workout_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            exercise_id INTEGER NOT NULL,
            workout_date TEXT NOT NULL,
            weight REAL NOT NULL,
            reps INTEGER NOT NULL,
            sets INTEGER NOT NULL,
            FOREIGN KEY (exercise_id) REFERENCES exercises(id)
        );
    """)

    connection.commit()
    connection.close()


def reset_database():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("DROP TABLE IF EXISTS workout_logs;")
    cursor.execute("DROP TABLE IF EXISTS exercises;")

    connection.commit()
    connection.close()

    create_tables()


def add_exercise(name, muscle_group):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO exercises (name, muscle_group)
        VALUES (?, ?);
    """, (name, muscle_group))

    connection.commit()
    exercise_id = cursor.lastrowid
    connection.close()

    return exercise_id


def list_exercises():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT id, name, muscle_group
        FROM exercises
        ORDER BY id;
    """)

    exercises = cursor.fetchall()
    connection.close()

    return exercises


def add_workout_log(exercise_id, workout_date, weight, reps, sets):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO workout_logs (
            exercise_id,
            workout_date,
            weight,
            reps,
            sets
        )
        VALUES (?, ?, ?, ?, ?);
    """, (exercise_id, workout_date, weight, reps, sets))

    connection.commit()
    log_id = cursor.lastrowid
    connection.close()

    return log_id


def list_workout_logs():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            workout_logs.id,
            exercises.name,
            exercises.muscle_group,
            workout_logs.workout_date,
            workout_logs.weight,
            workout_logs.reps,
            workout_logs.sets,
            workout_logs.weight * workout_logs.reps * workout_logs.sets AS volume
        FROM workout_logs
        JOIN exercises ON workout_logs.exercise_id = exercises.id
        ORDER BY workout_logs.id;
    """)

    logs = cursor.fetchall()
    connection.close()

    return logs


def update_workout_log(log_id, weight, reps, sets):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        UPDATE workout_logs
        SET weight = ?, reps = ?, sets = ?
        WHERE id = ?;
    """, (weight, reps, sets, log_id))

    connection.commit()
    updated_count = cursor.rowcount
    connection.close()

    return updated_count


def delete_workout_log(log_id):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        DELETE FROM workout_logs
        WHERE id = ?;
    """, (log_id,))

    connection.commit()
    deleted_count = cursor.rowcount
    connection.close()

    return deleted_count


def get_volume_report():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            exercises.name,
            exercises.muscle_group,
            SUM(workout_logs.weight * workout_logs.reps * workout_logs.sets) AS total_volume
        FROM workout_logs
        JOIN exercises ON workout_logs.exercise_id = exercises.id
        GROUP BY exercises.id
        ORDER BY total_volume DESC;
    """)

    report = cursor.fetchall()
    connection.close()

    return report
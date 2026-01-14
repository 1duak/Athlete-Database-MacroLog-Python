import sqlite3
from tkinter import *

# ====================================================
# Database Setup
con = sqlite3.connect("athletes.db")
cur = con.cursor()

# Athlete table
try:
    cur.execute("CREATE TABLE Athlete(name, sport, team)")
    data = [
        ("LeBron James", "Basketball", "Lakers"),
        ("Simone Biles", "Gymnastics", "USA Gymnastics"),
        ("Lionel Messi", "Football", "Inter Miami"),
        ("Babe Ruth", "Baseball", "Yankees"),
        ("Patrick Mahomes", "Football", "Chiefs")
    ]
    cur.executemany("INSERT INTO Athlete VALUES(?, ?, ?)", data)
    con.commit()
except:
    print("Athlete table already exists")

# MacroLog table
try:
    cur.execute("""
    CREATE TABLE MacroLog(
        athlete_name TEXT,
        date TEXT,
        protein INTEGER,
        carbs INTEGER,
        fat INTEGER,
        calories INTEGER
    )
    """)
    data = [
        ("LeBron James", "2025-10-18", 120, 250, 80, 3000),
        ("Simone Biles", "2025-10-18", 110, 200, 50, 2200),
        ("Lionel Messi", "2025-10-18", 100, 180, 40, 2100),
        ("Babe Ruth", "2025-10-18", 130, 220, 70, 2800),
        ("Patrick Mahomes", "2025-10-18", 125, 240, 75, 2900)
    ]
    cur.executemany("INSERT INTO MacroLog VALUES(?, ?, ?, ?, ?, ?)", data)
    con.commit()
except:
    print("MacroLog table already exists")

# WorkoutLog table
try:
    cur.execute("""
    CREATE TABLE WorkoutLog(
        athlete_name TEXT,
        date TEXT,
        workout_type TEXT,
        duration INTEGER,
        calories_burned INTEGER
    )
    """)
    data = [
        ("LeBron James", "2025-10-18", "Basketball", 90, 1000),
        ("Simone Biles", "2025-10-18", "Gymnastics", 120, 700),
        ("Lionel Messi", "2025-10-18", "Football", 90, 800),
        ("Babe Ruth", "2025-10-18", "Baseball", 60, 600),
        ("Patrick Mahomes", "2025-10-18", "Football", 90, 850)
    ]
    cur.executemany("INSERT INTO WorkoutLog VALUES(?, ?, ?, ?, ?)", data)
    con.commit()
except:
    print("WorkoutLog table already exists")

# ====================================================
# Global index
current = 0

# ====================================================
# Display athlete in entry boxes
def display(index):
    global current
    cur.execute("SELECT * FROM Athlete")
    athlete = cur.fetchall()[index]
    current = index

    entry_name.delete(0, END)
    entry_name.insert(END, athlete[0])
    entry_sport.delete(0, END)
    entry_sport.insert(END, athlete[1])
    entry_team.delete(0, END)
    entry_team.insert(END, athlete[2])

# ====================================================
# Navigation functions
def nextCmd():
    global current
    cur.execute("SELECT * FROM Athlete")
    allAthletes = cur.fetchall()
    if current < len(allAthletes) - 1:
        current += 1
        display(current)

def prevCmd():
    global current
    if current > 0:
        current -= 1
        display(current)

# ====================================================
# Clear entries
def clearCmd():
    entry_name.delete(0, END)
    entry_sport.delete(0, END)
    entry_team.delete(0, END)

# ====================================================
# Insert Athlete popup
def insertAthlete():
    def saveAthlete():
        cur.execute("INSERT INTO Athlete VALUES (?, ?, ?)",
                    (entry_new_name.get(), entry_new_sport.get(), entry_new_team.get()))
        con.commit()
        cur.execute("SELECT * FROM Athlete")
        display(len(cur.fetchall()) - 1)
        popup.destroy()

    popup = Toplevel(window)
    popup.title("Insert Athlete")

    Label(popup, text="Name:").grid(row=0, column=0)
    entry_new_name = Entry(popup)
    entry_new_name.grid(row=0, column=1)

    Label(popup, text="Sport:").grid(row=1, column=0)
    entry_new_sport = Entry(popup)
    entry_new_sport.grid(row=1, column=1)

    Label(popup, text="Team:").grid(row=2, column=0)
    entry_new_team = Entry(popup)
    entry_new_team.grid(row=2, column=1)

    Button(popup, text="Insert Details", command=saveAthlete).grid(row=3, column=0, columnspan=2)

# ====================================================
# Insert Macro popup
def insertMacro():
    cur.execute("SELECT name FROM Athlete")
    current_athlete = cur.fetchall()[current][0]

    def saveMacro():
        cur.execute("INSERT INTO MacroLog VALUES (?, ?, ?, ?, ?, ?)",
                    (current_athlete, entry_date.get(), int(entry_protein.get()), int(entry_carbs.get()),
                     int(entry_fat.get()), int(entry_calories.get())))
        con.commit()
        popup.destroy()

    popup = Toplevel(window)
    popup.title("Insert Macro")

    Label(popup, text="Date:").grid(row=0, column=0)
    entry_date = Entry(popup)
    entry_date.grid(row=0, column=1)

    Label(popup, text="Protein:").grid(row=1, column=0)
    entry_protein = Entry(popup)
    entry_protein.grid(row=1, column=1)

    Label(popup, text="Carbs:").grid(row=2, column=0)
    entry_carbs = Entry(popup)
    entry_carbs.grid(row=2, column=1)

    Label(popup, text="Fat:").grid(row=3, column=0)
    entry_fat = Entry(popup)
    entry_fat.grid(row=3, column=1)

    Label(popup, text="Calories:").grid(row=4, column=0)
    entry_calories = Entry(popup)
    entry_calories.grid(row=4, column=1)

    Button(popup, text="Insert Details", command=saveMacro).grid(row=5, column=0, columnspan=2)

# ====================================================
# Insert Workout popup
def insertWorkout():
    cur.execute("SELECT name FROM Athlete")
    current_athlete = cur.fetchall()[current][0]

    def saveWorkout():
        cur.execute("INSERT INTO WorkoutLog VALUES (?, ?, ?, ?, ?)",
                    (current_athlete, entry_date.get(), entry_type.get(), int(entry_duration.get()),
                     int(entry_calories.get())))
        con.commit()
        popup.destroy()

    popup = Toplevel(window)
    popup.title("Insert Workout")

    Label(popup, text="Date:").grid(row=0, column=0)
    entry_date = Entry(popup)
    entry_date.grid(row=0, column=1)

    Label(popup, text="Workout Type:").grid(row=1, column=0)
    entry_type = Entry(popup)
    entry_type.grid(row=1, column=1)

    Label(popup, text="Duration (min):").grid(row=2, column=0)
    entry_duration = Entry(popup)
    entry_duration.grid(row=2, column=1)

    Label(popup, text="Calories Burned:").grid(row=3, column=0)
    entry_calories = Entry(popup)
    entry_calories.grid(row=3, column=1)

    Button(popup, text="Insert Details", command=saveWorkout).grid(row=4, column=0, columnspan=2)

# ====================================================
# Display athlete details (single)
def displayAthleteDetails():
    cur.execute("SELECT * FROM Athlete")
    athlete = cur.fetchall()[current]
    athlete_name = athlete[0]

    cur.execute("SELECT date, protein, carbs, fat, calories FROM MacroLog WHERE athlete_name = ?", (athlete_name,))
    macros = cur.fetchall()

    cur.execute("SELECT date, workout_type, duration, calories_burned FROM WorkoutLog WHERE athlete_name = ?", (athlete_name,))
    workouts = cur.fetchall()

    popup = Toplevel(window)
    popup.title(f"{athlete_name} Details")
    text = Text(popup, width=100, height=30)
    text.pack()

    text.insert(END, f"Athlete: {athlete_name}\n")
    text.insert(END, f"Sport: {athlete[1]}\n")
    text.insert(END, f"Team: {athlete[2]}\n\n")

    text.insert(END, "Macro Logs:\n")
    if macros:
        for m in macros:
            text.insert(END, f"Date: {m[0]}, Protein: {m[1]}, Carbs: {m[2]}, Fat: {m[3]}, Calories: {m[4]}\n")
    else:
        text.insert(END, "No macro data available.\n")

    text.insert(END, "\nWorkout Logs:\n")
    if workouts:
        for w in workouts:
            text.insert(END, f"Date: {w[0]}, Type: {w[1]}, Duration: {w[2]} min, Calories Burned: {w[3]}\n")
    else:
        text.insert(END, "No workout data available.\n")

    Button(popup, text="Close", command=popup.destroy).pack(pady=10)

# ====================================================
# Display all athlete details
def displayAllAthleteDetails():
    cur.execute("SELECT * FROM Athlete")
    allAthletes = cur.fetchall()

    popup = Toplevel(window)
    popup.title("All Athlete Details")
    text = Text(popup, width=120, height=40)
    text.pack()

    for athlete in allAthletes:
        athlete_name = athlete[0]
        text.insert(END, f"Athlete: {athlete_name}, Sport: {athlete[1]}, Team: {athlete[2]}\n")

        cur.execute("SELECT date, protein, carbs, fat, calories FROM MacroLog WHERE athlete_name = ?", (athlete_name,))
        macros = cur.fetchall()
        text.insert(END, "Macro Logs:\n")
        if macros:
            for m in macros:
                text.insert(END, f"  Date: {m[0]}, Protein: {m[1]}, Carbs: {m[2]}, Fat: {m[3]}, Calories: {m[4]}\n")
        else:
            text.insert(END, "  No macro data available.\n")

        cur.execute("SELECT date, workout_type, duration, calories_burned FROM WorkoutLog WHERE athlete_name = ?", (athlete_name,))
        workouts = cur.fetchall()
        text.insert(END, "Workout Logs:\n")
        if workouts:
            for w in workouts:
                text.insert(END, f"  Date: {w[0]}, Type: {w[1]}, Duration: {w[2]} min, Calories Burned: {w[3]}\n")
        else:
            text.insert(END, "  No workout data available.\n")

        text.insert(END, "\n--------------------------\n\n")

    Button(popup, text="Close", command=popup.destroy).pack(pady=10)

# ====================================================
# Display athletes by sport
def cmdSportDisplay():
    sport = sportTypeVar.get()
    cur.execute("SELECT * FROM Athlete WHERE sport = ?", (sport,))
    athletes = cur.fetchall()

    popup = Toplevel(window)
    popup.title(f"Athletes in {sport}")
    text = Text(popup, width=120, height=40)
    text.pack()

    if athletes:
        for athlete in athletes:
            athlete_name = athlete[0]
            text.insert(END, f"Athlete: {athlete_name}, Sport: {athlete[1]}, Team: {athlete[2]}\n")

            # Macro Logs
            cur.execute("SELECT date, protein, carbs, fat, calories FROM MacroLog WHERE athlete_name = ?", (athlete_name,))
            macros = cur.fetchall()
            text.insert(END, "Macro Logs:\n")
            if macros:
                for m in macros:
                    text.insert(END, f"  Date: {m[0]}, Protein: {m[1]}, Carbs: {m[2]}, Fat: {m[3]}, Calories: {m[4]}\n")
            else:
                text.insert(END, "  No macro data available.\n")

            # Workout Logs
            cur.execute("SELECT date, workout_type, duration, calories_burned FROM WorkoutLog WHERE athlete_name = ?", (athlete_name,))
            workouts = cur.fetchall()
            text.insert(END, "Workout Logs:\n")
            if workouts:
                for w in workouts:
                    text.insert(END, f"  Date: {w[0]}, Type: {w[1]}, Duration: {w[2]} min, Calories Burned: {w[3]}\n")
            else:
                text.insert(END, "  No workout data available.\n")

            text.insert(END, "\n--------------------------\n\n")
    else:
        text.insert(END, f"No athletes found for sport: {sport}\n")

    Button(popup, text="Close", command=popup.destroy).pack(pady=10)

# ====================================================
# Delete Athlete
def deleteAthlete():
    global current
    cur.execute("SELECT * FROM Athlete")
    allAthletes = cur.fetchall()
    if len(allAthletes) == 0:
        return  # nothing to delete

    athlete_name = allAthletes[current][0]

    cur.execute("DELETE FROM Athlete WHERE name = ?", (athlete_name,))
    cur.execute("DELETE FROM MacroLog WHERE athlete_name = ?", (athlete_name,))
    cur.execute("DELETE FROM WorkoutLog WHERE athlete_name = ?", (athlete_name,))
    con.commit()

    if current > 0:
        current -= 1
    display(current)

# ====================================================
# GUI Layout
window = Tk()
window.title("Athlete Tracker")

Label(window, text="Name:").grid(row=0, column=0)
Label(window, text="Sport:").grid(row=1, column=0)
Label(window, text="Team:").grid(row=2, column=0)

entry_name = Entry(window)
entry_sport = Entry(window)
entry_team = Entry(window)

entry_name.grid(row=0, column=1)
entry_sport.grid(row=1, column=1)
entry_team.grid(row=2, column=1)

Button(window, text="Insert Athlete", command=insertAthlete).grid(row=3, column=0)
Button(window, text="Clear", command=clearCmd).grid(row=3, column=1)
Button(window, text="Prev", command=prevCmd).grid(row=5, column=0)
Button(window, text="Next", command=nextCmd).grid(row=5, column=1)
Button(window, text="Insert Macro", command=insertMacro).grid(row=7, column=0)
Button(window, text="Insert Workout", command=insertWorkout).grid(row=7, column=1)
Button(window, text="Display Athlete Details", command=displayAthleteDetails).grid(row=8, column=0)
Button(window, text="Display All Athlete Details", command=displayAllAthleteDetails).grid(row=8, column=1)
Button(window, text="Delete Athlete", command=deleteAthlete).grid(row=9, column=0, columnspan=2)

# Dropdown for sport
sportTypeVar = StringVar()
list_sports = ['Basketball', 'Gymnastics', 'Football', 'Baseball']
sportTypeVar.set('Basketball')
OptionMenu(window, sportTypeVar, *list_sports).grid(row=10, column=1)

Button(window, text="Display By Sport", command=cmdSportDisplay).grid(row=10, column=0)

display(0)
window.mainloop()

import sqlite3
conn = sqlite3.connect("habits.db")
import pandas as pd
import numpy as np
from datetime import datetime

def load_habits():
    try:
        df = pd.read_sql("SELECT * FROM habits", conn)
        return df
    except:
        return pd.DataFrame(columns=["Date","Habit","Status"])
    
def save_habits(df):
     df.to_sql(
        "habits",
        conn,
        if_exists="replace",
        index=False
    )

def view_habits(df):
    if df.empty:
        print("\nNo habits found. \n")
        return
    
    print("\n HABIT TRACKER \n")
    print(df)

    total=len(df)
    completed=np.sum(df["Status"]== "Done")

    completion_rate=(completed/total)*100

    print("\n ANALYTICS ")
    print(f"Total habits logged: {total}")
    print(f"Completed habits: {completed}")
    print(f"Completion rate: {completion_rate:.2f}%")

    print("\n Habit status count")
    print(df["Status"].value_counts())

def add_habit(df):
        name=input("Enter habit name: ")
        today=datetime.now().strftime("%Y-%m-%d")

        new_row=pd.DataFrame([{"Date":today, "Habit": name, "Status": "Not Done"}])
        
        df=pd.concat([df,new_row], ignore_index=True)

        print(f"\n{name} added successfully!\n")
        return df
    
def mark_done(df):
    name=input("Enter habit name to be marked as done: ")
    today=datetime.now().strftime("%Y-%m-%d")

    matches=(df["Habit"].str.lower()==name.lower())&(df["Date"]==today)

    if matches.any():
            df.loc[matches, "Status"]="Done"
            print(f"\n{name} marked as completed!\n")

    else:
           print("\n Habit for today not Found.\n")
    return df

def delete_habit(df):
    name=input("Enter name to delete: ")
    df=df[df["Habit"].str.lower()!=name.lower()]
    print(f"\n{name} deleted successfully\n")
    return df

def view_streaks(df):
    if df.empty:
        print("\nNo habits found\n")
        return
    
    print("\nHABIT STREAKS\n")

    completed_df=df[df["Status"]=="Done"]

    if completed_df.empty:
        print("No completed habits yet\n")
        return
    
    habits=completed_df["Habit"].unique()

    for habit in habits:
        habit_data=completed_df[completed_df["Habit"]==habit]
        
        dates = pd.to_datetime(habit_data["Date"])

        dates = sorted(dates.dt.date.unique())
        
        streak = 1
        max_streak=1

        if len(dates) == 1:
         max_streak=1

        else:
            for i in range(1,len(dates)):
                difference=(dates[i]-dates[i-1]).days

                if difference==1:
                    streak+=1
                    max_streak=max(max_streak,streak)
                else:
                    streak=1
                
                print(f"{habit}:{max_streak} day streak")

def main():
    df=load_habits()

    while True:
        print("""
              HABIT TRACKER MENU
              1.View habits
              2.Add habit
              3.Mark habit as done
              4.Delete habit
              5.View streaks
              6.Save and Exit
              """)
             
        choice = input("Choose an option: ").strip()
        if choice == "1":
            view_habits(df)
        
        elif choice == "2":
         df=add_habit(df)
         save_habits(df)

        elif choice == "3":
         df=mark_done(df)
         save_habits(df)

        elif choice == "4":
         df=delete_habit(df)
         save_habits(df)

        elif choice == "5":
            view_streaks(df)

        elif choice == "6":
          print("\nProgress saved\n")
          print("See you tomorrow")
          break

        else:
         print("\n Invalid option. Try again.\n")
main()
conn.close()

           

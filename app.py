# app.py
#Study Time Tracker - estimate weekly study hours from daily input

def main():
    print("Welcome to Study Time Tracker!")

    # Prompt user for hours studied today
    hours_input = input("How many hours did you study  today? ")

    #Validate input
    try:
        hours = float(hours_input)
    except ValueError:
        print("Please enter a valid numeric value (eg., 2 or 2.5).")
        return
    
    # Compute weekly estimate
    weekly_hours =hours * 7

    # Show result
    print(f"You are on track to study {weekly_hours:.1f} hours this week.")

if __name__=="__main__":
    main()
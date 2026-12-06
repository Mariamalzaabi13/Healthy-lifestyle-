Project: Healthy Lifestyle App

What the app does and how it works: Our app is designed to help people manage their lifestyle and live a healthier life without worrying about health issues. A main menu that connects 5 sections when running the program: Creating a profile (profiles.py), checking the bmi and answering health questions (bmi.py), receiving diet suggestions (diet.py), calculating calories (calories.py), and managing medicine and water intake reminders (reminders.py). 

How to run it: Using google colab to run the (.py) files all in one folder.

Course concepts: 
Lists and dictionaries: we used in  reminders.py reminder_menu() , calories.py inside load_calorie_records() and save_calorie_record() to organize saved calorie entries.

For and while loops: Used in calories.py inside run_calorie_menu() while loop for the menu and display_saved_records() for loop to print records. 

If / else/ and elif: Used in main.py in calories.py inside calculate_daily_calories().

Tuples: Was used in calories.py inside calculate_daily_calories() to return maintenance calories, and the suggested calories. Also in reminders.py inside reminder_menu() checking (“2”, “3”). And also in bmi.py inside get_measurements() it returns (weight, height)as tuple.

 Error handling: We used in bmi.py get_measurements(), diet.py get_number(), profiles.py load_profile(), reminders.py reminder_menu().

Input and output (.txt / .csv) : profiles.py (UserProfile.save() and load_profile() using profiles.txt), reminders.py (add_reminder() and reminder_menu() using reminders.txt).

Sorting: reminders.py in reminder_menu() using sorted to sort pending reminders by time, also searching by username in profiles.py and reminders.py .

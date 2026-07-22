temperature = int(input("Enter today's temperature in Celcius:"))

if temperature < 10:
    activity = "Indoor games"
    print("It is cool today, outdoor activity not recomemnded.")
    print("Do", activity)
else:
    activity = "Outdoor sports"
    print("It is warm today.")
    print("Do some", activity)

is_raining = input("Is it raning today (Yes/No):")

if is_raining == "yes":
    print("Choose an indoor activity or wear a rain coat")

homework_time = int(input("Enter the amount of time you study:"))

if homework_time > 50:
    needs_break = "yes"  
    print("You have a long session ahead of you")   
    print("Take as many breaks as your body needs before your", activity)
else:
    needs_break = "No"
    print("You have a short session ahead of you")
    print("You should not require breaks before your", activity)

has_free_time = input("Do you have free time today (Yes/No)")

if has_free_time == "Yes":
    final_task = "hobby time"
    print("You have free time today.")
    print("Enjoy your", final_task)
else:
    final_task = "Extra curricular activities"
    print("You don't have much free time today.")
    print("Beacause you have", final_task)

print("")
print("Daily activity check complete !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!! congratulations")


print("===== DAILY ACTIVITY PLANNER =====")
print("Temperature:", temperature)
print("Activity Chosen:", activity)
print("Raining:", is_raining)
print("Study Break Needed:", needs_break)
print("Final Task:", final_task)
print("====================================")

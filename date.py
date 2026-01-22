from datetime import datetime, date, time 

today = date.today()
print("Today's date:", today)

tomorrow = today.replace(day=today.day + 1)


right_now = datetime.now()
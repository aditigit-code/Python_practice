import datetime
import bday_msg

today=datetime.date.today()
next_birthday=datetime.date(2026,6,10)
days_away=next_birthday - today
if today==next_birthday:
  print(bday_msg.random_message)
else:
  print(f"My next birthday is {days_away.days} days away!")
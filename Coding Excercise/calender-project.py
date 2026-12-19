
import calendar

y = int(input("Enter your year: "))

print("\n****** CALENDAR ******")

Cal = calendar.TextCalendar(calendar.SUNDAY)
# Sunday because the first day of the week will be Sunday

i = 1
while i <= 12:
    Cal.prmonth(y, i)
    i+=1
#  Swimming Pool Entry Checker 
print ("=== Swimming Pool Entry Checker ===")

age = int(input("How old are you? "))
can_swim = input("Can you swim 20 metres? (yes / no): ")
adult_here = input("Is an adult with you? (yes / no): ")

print()
print("===Entry Decision ===")
print("-" * 32)

if age < 5:
    print("Age group  : Toddler")
elif age < 11:
    print("Age group  : Child")
elif age < 18:
    print("Age group  : Teen")
else:
    print("Age group  : Adult")

if can_swim == "yes" and adult_here == "yes":
    print("Deep pool  : Allowed - you can swim and an adult is with you.")
if not  (adult_here == "yes"):
    print("Reminder  : No adult with you - tell the lifegaurd.")       

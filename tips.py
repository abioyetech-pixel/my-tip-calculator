print ("Welcome to Abioye tip calculator.")
question = input("What was the total bill in naira?\n")
percentage = input("What percentage would you like to give? 10, 12, 20 or 30\n")
convert_percent = int(percentage) / 100
to_share = input("How many people are to share the bills?\n")

bills = float(question) * float(convert_percent) + float(question) 
per_person = float(bills) / int(to_share)
convert_per_person = round(per_person, 2)
convert_per_person = "{:.2f}".format(per_person)
print("Each person should pay:  " + str(convert_per_person))


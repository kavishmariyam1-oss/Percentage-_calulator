totalmarks =int(input("Enter Total marks :"))
obtainedmarks  = int(input("Enter Obtained marks :"))
percentage = (obtainedmarks / totalmarks) * 100
print("Your Percentage is:", percentage,"%")
if percentage >= 50 :
	print("Congrulations ! You Passed.")
else :
		print("Sorry , You Failed .")
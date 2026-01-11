#check if there is a medical cause
mc=input("Is there a medical cause (say Y or N): ")
#see what number the attendence is
atten=int(input("What is your attendence: "))
#if there is medical cause they are allowed
if mc=="Y":
    print("allowed")
else: 
    if atten>=75:
        print("allowed")
    else:
        print("not allowed")
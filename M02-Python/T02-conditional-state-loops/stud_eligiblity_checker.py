marks=int(input())
attendance=int(input())
project_completion=input()

if marks>=60 and attendance>=75:

    if project_completion=="yes":
        print("Eligible")
    else:
        print("Not Eligible")
else:
    print("Not Eligible")

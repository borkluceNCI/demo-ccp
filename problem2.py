height = input("Enter your height in cantimeters: ")
age = input("Enter your age: ")

rw = (int(height)-100+ int(age)/10) * 0.9
print("Your recommended weight is " + str(rw))


file_reader = open("housing_factors.csv", "r")

#criteria_dict will store all the CSV data in a nested dictionary
# the outer keys represent the facto names like ("class_year") and each one matches to a inner dictionary,
# example:# {"class_year": {"Freshman": 4, "Sophomore": 3, "Junior": 2, "Senior": 1}, ...}
criteria_dict = {}

next(file_reader)  # skip the header row


#Step 1: Read the CSV file and create criteria_dict
for line in file_reader:
    line_split = line.strip().split(",") # split each line into 3 parts (factor,answer, and points) seperated by commmas
    criteria = line_split[0] #example: "class_year"
    answers = line_split [1] #example: "Freshman"
    score = int(line_split[2]) #example 4- coverts text into a number

    #If it is the first time seeing the criteria,
    # create a empty dictionary for it before adding the answers
    # the answer will get paired with the appropiate point value
    if criteria not in criteria_dict:
        criteria_dict[criteria] = {}
    
    #stores the point value for each answer under its criteria
    # Example: criteria_dict["class_year"]["Freshman"] = 4
    criteria_dict[criteria][answers] = score

 
file_reader.close()  #Since we are done reading the file we can close it 

#Step 2: Asking user input for each qquestion and returning their total housig points.
point_total = 0

#Goes through and loops through each criteria from the CSV file
for criteria in criteria_dict:
    #Shows the user what are the valid keys (answer choices) for each question
    print(criteria_dict[criteria].keys())
    #Ask the user a question for a certain criteria 
    answer = input("What is your" +" "+ criteria + "? " + ":")
    #This checks to see how many points that answer is worth for that certain criteria
    points = criteria_dict[criteria][answer]

    #Senior follow-up question using conditional statment (if):
        #- This question wll oly be asked if the user answered hte following criteria:
        # class_year = "Senior"
    if criteria == "class_year" and answer == "Senior":
        graduating_answer = input("Are you about to graduate? (yes/no)")
        #If the confirm they are a senior and graduating this year it overrides thir poits to 0,
        #instea of the normal point value for seniors
        if graduating_answer.lower() == "yes":
            points = 0
    if criteria == "accommodation_need" and answer == "significant":
        urgent_answer = input("Do you need placement before the general housing deadline? (yes/no)")
        if urgent_answer.lower() == "yes":
            points += 2  # extra priority boost for urgent cases
    point_total += points 
    



# Step 3: Equation-based question: college credit calculator
#The user would input the amount of credits thy have so far. 
#Takes their amount of credits and divides by 30 to keep this factor to be the same point value like others.
# example about 120 credits / 30 would at an addtioanl 4 points to their total
completed_credits = input("How many credits have you completed so far?: ")
equation_points = int(completed_credits) / 30
point_total += equation_points


#Step 4 show the final results 
print("You have", str(round(point_total)), "housing points")


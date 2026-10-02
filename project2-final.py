

file_reader = open("housing_factors.csv", "r")

#criteria_dict stores the data from the CSV into nested dictionaries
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
    if criteria not in criteria_dict:
        criteria_dict[criteria] = {}
    
    #stores the point value for each answer under its criteria
    criteria_dict[criteria][answers] = score

 #This is simply to check if the dictionary was built
file_reader.close()  # done reading the CSV, so it closes the CSV file


point_total = 0


for criteria in criteria_dict:
    print(criteria_dict[criteria].keys())
    answer = input("What is your" +" "+ criteria + "? " + ":")
    points = criteria_dict[criteria][answer]
    if criteria == "class_year" and answer == "Senior":
        graduating_answer = input("Are you about to graduate? (yes/no)")
        if graduating_answer.lower() == "yes":
            points = 0
    point_total += points 




completed_credits = input("How many credits have you completed so far?: ")
equation_points = int(completed_credits) / 30
point_total += equation_points



print("You have", str(round(point_total)), "housing points")


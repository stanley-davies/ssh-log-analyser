def attempts(file, data, counter):
    for line in file:
        if "failed password" in line.lower():
            data.append(line.strip())
            counter = counter + 1
    return data, counter

#With makes the file close after the task is finished

with open("test_data.txt") as file:
    data = []
    counter =0 
    fail_lines, count = attempts(file,data,counter)

with open("test_results.txt", "w") as myfile:
    for line in fail_lines:
        myfile.write(line + "\n")
    myfile.write("Failed attempts: " + str(count) + "\n")
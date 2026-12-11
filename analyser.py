file = open("test_data.txt")
data = []
counter =0 
def attempts(file, data, counter):
    for line in file:
        if "failed password" in line.lower():
            data.append(line.strip())
            counter = counter + 1
    return data, counter

var1, var2 = attempts(file,data,counter)

print(var1,var2)
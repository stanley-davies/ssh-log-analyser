ip_index = []

def attempts(file, data, counter):
    for line in file:
        if "failed password" in line.lower():
            data.append(line.strip())
            counter = counter + 1
    return data, counter

def ip_extract(line):    
    ip_line = line.split()
    ip_num = ip_line.index("from")+1
    return ip_line[ip_num]
    
def ip_count(ip_index):
    ip_counter = {}
    for ip in ip_index:
        if ip in ip_counter:
            ip_counter[ip] = ip_counter[ip] + 1 
        else:
            ip_counter[ip] = 1
    return ip_counter

def ip_suspicious(ip_counter):
    ip_suspicious_list = {}
    for ip in ip_counter:
        if ip_counter[ip] >= 3:
            ip_suspicious_list[ip] = [ip_counter[ip], True]
        else:
            ip_suspicious_list[ip] = [ip_counter[ip], False]


#With open makes the file close after the task is finished


with open("test_data.txt") as file:

    data = []

    counter =0 

    fail_lines, count = attempts(file,data,counter)


with open("test_results.txt", "w") as myfile:
    for line in fail_lines:

        myfile.write(line + "\n")

    myfile.write("Failed attempts: " + str(count) + "\n")

for line in fail_lines:

    ip_index.append(ip_extract(line))
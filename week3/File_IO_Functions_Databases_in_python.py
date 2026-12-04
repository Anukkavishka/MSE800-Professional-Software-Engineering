""" File I/O, Functions, and Databases in Python 
we will discuss the following topics: 
File processing
Venn Diagrams
Module
Namespace
More on Functions
Database
"""

## File I/O
## import os
#print(f"cwd : {os.getcwd()}")  - # useful for debugging the current working directory

""" filedata = open("junk.txt")
lines = filedata.readlines()
for line in lines:
    print(line[0:-1])
filedata.close() """

# same as above but using 'with' statement which automatically closes the file
""" with open("junk.txt", "r") as filedata:
    lines = filedata.readlines()
    for line in lines:
        print(line[0:-1]) """
        
""" mean_temps = []        
with open("mean_temprature.txt", "r") as filedata:
    lines = filedata.readlines()
    for line in lines:
        month , day , hour , temp = line.strip().split() # when no splitting character is specifiec, split() removes all the whitespacea
        print(f"Month: {month}, Day: {day}, Hour: {hour}, Temp: {temp}")
        mean_temps.append(float(temp))
print(f"max temperature: {max(mean_temps)}") """

with open("christchurch_sunshine.csv", "r") as filedata:
    #line = filedata.readline()
    """
    readline(), read(), and iteration (for line in file:) all advance this pointer automatically.
    The pointer starts at position 0 (beginning of file) when you open it.
    Each read operation moves the pointer forward by the number of bytes read.
    If you iterate over the file after calling readline() a few times, 
    iteration will start from the current pointer position, not from the beginning.
    """
    
"""     while line and line.strip():
        line = filedata.readline()
    filedata.readline() # skip the section heading
    filedata.readline() # skip the section header
    
    for line in filedata:
        if not line.strip():
            break
        fields = line.strip().split(",")
        date = fields[1]
        print(int(date[4:6]), int(date[6:8]), float(fields[3]))
 """

## Write to sunshine readings to a new file
with open("christchurch_sunshine.csv", "r") as filedata:
    #line = filedata.readline()
    """
    readline(), read(), and iteration (for line in file:) all advance this pointer automatically.
    The pointer starts at position 0 (beginning of file) when you open it.
    Each read operation moves the pointer forward by the number of bytes read.
    If you iterate over the file after calling readline() a few times, 
    iteration will start from the current pointer position, not from the beginning.
    """
    
"""     while line and line.strip():
        line = filedata.readline()
    filedata.readline() # skip the section heading
    filedata.readline() # skip the section header
    
    for line in filedata:
        if not line.strip():
            break
        fields = line.strip().split(",")
        date = fields[1]
        print(int(date[4:6]), int(date[6:8]), float(fields[3]))
 """

## write to file
# writing sunshine reading to a new file

def write_sunshine_readings(month, date, hours_of_sunshine):
    with open("christchurch_sunshine_output.csv", "a", encoding="utf-8") as filedata:
        filedata.write(f"{month},{date},{hours_of_sunshine:.3f}\n")

with open("christchurch_sunshine.csv", "r") as filedata:
    line = filedata.readline()

    while line and line.strip():
        line = filedata.readline()
    filedata.readline() # skip the section heading
    filedata.readline() # skip the section header
    
    for line in filedata:
        if not line.strip():
            break
        fields = line.strip().split(",")
        date = fields[1]
        print(int(date[4:6]), int(date[6:8]), float(fields[3]))
        write_sunshine_readings(int(date[4:6]), int(date[6:8]), float(fields[3]))

    
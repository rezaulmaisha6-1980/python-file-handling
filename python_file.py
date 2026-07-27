
# python file handling

# with open("personal.txt", 'a') as file:
#     file.write(" Hi!, Md. Rezaul Haque.\n")
#     file.write(" I am a Primary School Teacher.\n")
#     file.write(" I am Bangladeshi.\n")
#     file.write(" I like python language.\n")
   
# with open("personal.txt", "r") as read_file:
#     reader = read_file.read()
#     print(reader)
    
# import csv
    
# with open("personal.csv", 'a', newline='') as csv_file:
#     writer = csv.writer(csv_file)
    
#     writer.writerow(["Name", "Age", "Country"])
#     writer.writerow(["Reza", "23", "Bangladesh"])
#     writer.writerow(["Robi", "25", "India"])
#     writer.writerow(["Thapa", "30", "Nepal"])

# with open("personal.csv", "r") as read_file:
#     reader = csv.reader(read_file)
#     for row in reader:
        
#         print(row)
        
        
        
        
import json

data =[{
    "Name": "Rezaul",
    "Age": 34,
    "Country": "Bangladesh"
},
{
    "Name": "Rohit",
    "Age": 35,
    "Country": "Bangladesh"
}
       
]

with open("personal.json", "w") as json_file:
    json.dump(data, json_file)
    
    
with open("personal.json", "r") as read_json:
    reader = json.load(read_json)
    for r in reader:
     print(r['Name'], r["Age"], r["Country"])
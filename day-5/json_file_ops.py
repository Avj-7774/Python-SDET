# # #CSV read/write example
# # import csv

# # data = [
# #     ['id', 'name, 'score],
# #     ['1', 'Alice', '85'],
# #     []

# # ]


# # Import Json

# with open("user.json", "r") as file:

#     data = json.load(file)

# for user in data:
#     if user["version"] >5.1:
#         print("name", user["name"])
#         print("ID :", user["id"])
#         print("language:", user["language"])
#         print("virson:", user["version"])

with open("logdata.log", "r") as file:
    for line in file:
        if "ERROR" in line:
            print("Failure log found")
            print(line.strip())
print("=================================")
with open("demo_file.txt", encoding="utf-8-sig") as filedata:
    lines = filedata.readlines()

print(" Line Count:", len(lines))
fairy_count = 0
for line in lines:
    if line.lower().__contains__("fairy"):
        fairy_count += 1
print("Writing Fairy Count:", fairy_count)

with open("fairy_count.txt", "w", encoding="utf-8") as outfile:
    outfile.write(str(fairy_count))
print("Fairy count written to fairy_count.txt")
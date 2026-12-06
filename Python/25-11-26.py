# import csv
# import json
# destination=r'C:/Users/mopid/Desktop/file handling/'
# with open(destination+'3rdDayCsv.csv','w+',newline='')as file:
#     csvwrite=csv.writer(file)
#     csvwrite.writerow(['name','marks','per','avg'])
#     csvwrite.writerow(['sumanth',961,96.1,90])
#     csvwrite.writerow(['venkat',561,56.1,56])
#     csvReader=csv.DictReader(file)
#     file.seek(0)
#     for row in csvReader:
#         file1=open(destination+'3rdDayjason.jason','a+',newline='')
#         json.dump(row,file1)
#         file1.write(',')
#         file1.close
#         print(row)




destination=r'C:/Users/mopid/Desktop/file handling/'
with open(destination + 'students.txt', 'a+', newline='') as file:
    while True:
        name=input("Enter student name: ")
        if name=='exit':
            break
        file.write(name + ' ')
        total=0
        for marks in range(1, 6):
            marks=int(input('Enter marks: '))
            file.write(str(marks)+' ')
            total+=marks
        percentage=(total/500)*100
        average=total/5
        file.write(str(total)+' ')
        file.write(str(average)+' ')
        file.write(str(percentage)+'\n')
print("Students details saved successfully!")

# nums=[1,2,3,4,5]
# it1=iter(nums)
# try:
#     print(next(it1))
#     print(next(it1))
#     print(next(it1))
#     print(next(it1))
#     print(next(it1))
#     print(next(it1))
# except StopIteration:
#     print('Maxinum element reached')



# dict1={'name':'sumanth','city':'Inkollu','work':'Tension work'}
# dictit1=iter(dict1.items())
# try:
#     print(next(dictit1))
#     print(next(dictit1))
#     print(next(dictit1))
#     print(next(dictit1))
# except StopIteration:
#     print('No more values in dictionary')




# for i in range(1,10):
#     print(i)

                #how for loop work internally
# iterator=iter(range(1,10))
# while True:
#     try:
#         element=next(iterator)
#         print(element)
#     except StopIteration:
#         break




# #real time application of iterator
# destination='C:/Users/mopid/Desktop/file handling/'
# with open(destination+'students.txt','r')as file:
#     fileitr=iter(file)
#     try:
#         print(next(fileitr))
#         print(next(fileitr))
#         print(next(fileitr))
#     except:
#         print('Max line reached')





# class Evennumber:
#     def __init__(self,num):
#         self.start=2
#         self.num=num
#     def __iter__(self):
#         return self
#     def __next__(self):
#         val=self.start
#         if val<=self.num:
#             self.start+=2
#             return val
#         raise StopIteration
# obj = Evennumber(10)
# try:
#     print(next(obj))
#     print(next(obj))
#     print(next(obj))
#     print(next(obj))
#     print(next(obj))
#     print(next(obj))
# except StopIteration:
#     print('Max limit reach')




# class Oddnumber:
#     def __init__(self,num):
#         self.start=1
#         self.num=num
#     def __iter__(self):
#         return self
#     def __next__(self):
#         val=self.start
#         if val<=self.num:
#             self.start+=2
#             return val
#         raise StopIteration
# obj = Oddnumber(10)
# try:
#     print(next(obj))
#     print(next(obj))
#     print(next(obj))
#     print(next(obj))
#     print(next(obj))
#     print(next(obj))
# except StopIteration:
#     print('Max limit reach')




class primenum:
    def __init__(self,num):
        self.start=2
        self.num=num
    def __iter__(self):
        return self
    def __next__(self):
        while self.start<=self.num:
            val=self.start
            self.start+=1
            count=0
            iterator=iter(range(1,val+1))
            while True:
                try:
                    i=next(iterator)
                    if val%i==0:
                        count+=1
                except StopIteration:
                    break
            if count==2:
                return val
        raise StopIteration
obj=primenum(10)
try:
    print(next(obj))
    print(next(obj))
    print(next(obj))
    print(next(obj))
    print(next(obj))
except StopIteration:
    print('Max limit reached')











from openpyxl import load_workbook
class ExcelIterator:
    def __init__(self, filename):
        self.file = load_workbook(filename, read_only=True)
        self.sheet = self.file.active
        self.reader = self.sheet.iter_rows(values_only=True)
        self.header = next(self.reader)
    def __iter__(self):
        return self
    def __next__(self):
        try:
            return next(self.reader)
        except StopIteration:
            self.file.close()
            raise StopIteration
obj = ExcelIterator(r'C:/Users/mopid/Desktop/Smartphone_Sales_Connected_Uncleaned.xlsx')
while True:
    try:
        row = next(obj)
        print(row)
    except StopIteration:
        print("Excel reading completed")
        break
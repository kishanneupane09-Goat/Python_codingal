#take marks as input from the user
math=int(input("Enter marks for Math: "))
science=int(input("Enter marks for Science: "))
english=int(input("Enter marks for English: ")) 
hindi=int(input("Enter marks for Hindi: "))
#calculate total marks
total_marks=math+science+english+hindi
print("The sum of math marks, science marks, english marks and hindi marks is", total_marks)

percentage=(total_marks/400)*100
print(end="percentage Mark = ")
print(percentage)
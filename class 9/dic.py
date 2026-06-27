# 1. Student Marks App: Write a program that:

#              a) Adds a student name and marks

#              b) Prints the marks if the student exists

print('Welcome to the student_marks app! ')




student_marks={}

while True:
    print('you can do these things\n1.see marks\n2.delete marks\n3.add marks\n4.close app')

    answ=int(input('what will it be? pls enter the number '))
    

    if answ==1:


        # print('here are the marks ',student_marks.items())
        name_student=input('what is there name')
        if name_student in student_marks:
            print('yes we have',name_student)
        else:
            print('the student does not exist in this program ): ')


    elif answ==2:
        answer2=input('wich student should i delete? ')
        student_marks.pop(answer2)

    elif answ==3:
        name=input('what is the name? ')
        marks=input('what is her/his mark? ')

        student_marks[name]=marks
        print('the student has been added')




    elif answ==4:
        print('program cloasing')
        break



    else:
        print('error i think you wrote the number wrong')


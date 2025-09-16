def letter_grade(average):
    if average > 89:
        return "Letter Grade is A"
    elif average > 79:
        return "Letter Grade is B"
    elif average > 69:
        return "Letter Grade is C"
    else:
        return "Letter Grade is D"

name= input('Enter the student\'s name: ')
grade1 = int(input("List: "))
grade2 = int(input(""))
grade3 = int(input(""))
grade4 = int(input(""))
grade5 = int(input(""))
list = [grade1, grade2, grade3, grade4, grade5]
average = sum(list) / 5
print(name)
print("Average:", average)
print(letter_grade(average))


#class assignment2 multiple function file
class classAssignment2():

    # Create a class and function, and list out the items in the list
    def Subfields():
        print("Sub-fields in AI are:")
        subFields_List=['Machine Learning','Neural Networks','Vision','Robotics','Speech Processing','Natural Language Processing'];
        for subfield in range(len(subFields_List)):
            print(subFields_List[subfield])

    # Create a function that checks whether the given number is Odd or Even
    def oddEven():
        num=int(input("Enter a value : "))
        if(num%2==0):
            print(num," is Even number")
        else:
            print(num," is Odd number")

    # Create a function that tells elegibility of marriage for male and female according to their age limit like 21 for male and 18 for female
    def Elegible():
        gender=input("Enter you Gender (Male/Female) : ")
        age=int(input("Enter you Age : "))
    
        if (gender.lower()=='male' and age>=21):
                print("Your Gender:",gender)
                print("Your Age:",age)
                print("ELIGIBLE") 
        elif (gender.lower()=='female' and age>=18):
                print("Your Gender:",gender)
                print("Your Age:",age)
                print("ELIGIBLE")
        else:
                print("Your Gender:",gender)
                print("Your Age:",age)
                print('NOT ELIGIBLE')

    # calculate the percentage of your 10th mark
    def percentage():
        total=0
        for sub in range(1,6):
            subject_val= int(input(f"enter the mark of subject {sub}"))
            total=total+subject_val
        
        print('Total: ',total)
        print('Average: ', (total/5),'%')

    #print area and perimeter of triangle using class and functions
    def triangle():
        height=int(input("Enter the Height of the triangle: "))
        breadth=int(input("Enter the breadth of the triangle: "))
    
        area_of_triangle = (height*breadth)/2
    
        print("Area formula: (Height*Breadth)/2 ")
        print("Area of Traingle :",area_of_triangle)
    
        height1 = int(input("Enter the Height1 of the Perimeter of triangle:"))
        height2 = int(input("Enter the Height2 of the Perimeter of triangle:"))
        breadth1 = int(input("Enter the Breadth of the Perimeter of triangle:"))
        
        perimeter_of_triangle = height1+height2+breadth1
        
        print("Perimeter formula: Height1+Height2+Breadth")
        print("Perimeter of Traingle:", perimeter_of_triangle)
        
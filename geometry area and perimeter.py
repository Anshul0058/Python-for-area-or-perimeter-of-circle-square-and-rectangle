print("square")
print("rectangle")
print("circle")
shape= input("Choose a shape from above:")
if shape== "square":
     choice=input("Area or Perimeter?")
     if choice=="area":
        print("you chose square")
        length= float(input("what is the length?"))
        print("Area=", length*length)
     elif choice== "perimeter":
        length= float(input("what is the length?"))
        print("Perimeter=", 4*length)
elif shape== "rectangle":
    choice=input("Area or Perimeter?")
    if choice=="area":
        print("you chose rectangle")
        length= float(input("what is the length?"))
        breadth= float(input("what is the breadth?"))
        print("Area=", length*breadth)
    elif choice== "perimeter":
        length= float(input("what is the length?"))
        breadth= float(input("what is the breadth?"))
        print("Perimeter=",2*length+breadth)
elif shape== "circle":
    choice=input("Area or Perimeter?")
    if choice=="area":
        print("you chose circle")
        radius= float(input("what is the radius?"))
        print("Area=",22/7*radius*radius)
    elif choice== "perimeter":
        radius= float(input("what is the radius?"))
        print("Perimeter=",2*22/7*radius)
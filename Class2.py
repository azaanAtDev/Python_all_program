# Given primary_colors = [("red", "#FF0000"), ("green", "#00FF00"), ("blue", "#0000FF")].
# Write a line of code to unpack the first element into two variables, color_name and hex_code, and print them.

primary_colors = [("red", "#FF0000"), ("green", "#00FF00"), ("blue", "#0000FF")]
var=primary_colors[0]
var1=primary_colors[1]
var2=primary_colors[2]
# print(var)
# print(var1)
# print(var2)
a,b=var
c,d=var1
e,f=var2
print("colour name",a)
print("hex code",b)
print("2nd colour name",c)
print("hex code ",d)
print("4th colour name",e)
print("hex code name",f)
student={"name":"tushar","age":18,"city":"shanghai"}

#1.Write a program to create and print a dictionary.
print(student)

#2.Write a program to access a value from a dictionary using its key.
print("name=",student["name"])
print("age=",student["age"])
print("city=",student["city"])

#3.Write a program to add a new key-value pair to a dictionary.
student["grade"]="a"
print(student)

#4.Write a program to update an existing value in a dictionary.
student["grade"]="b"
print(student)

#5.Write a program to remove a key from a dictionary.
student.pop("age")
print(student)

#6.Write a program to count the number of keys in a dictionary.
print(len(student))

#7.Write a program to check if a key exists in a dictionary.
print("name" in student)

#8.Write a program to merge two dictionaries.
student1={"name":"yash" ,"age":18,"city":"shanghai"}
student.update(student1)
print(student)

#9.Write a program to print all keys and values separately.
print("keys=",student.keys())
print("values=",student.values())

#10.Write a program to find the key with the maximum value.
d = {"a": 10, "b": 50, "c": 30}
print(max(d, key=d.get))



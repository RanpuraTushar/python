# 21.Write a program to read a text file and display its contents.
f = open("data.txt", "r")
print(f.read())
f.close()

# 22.Write a program to write data to a text file.
f = open("sample.txt", "w")
f.write("This is Python programming.")
f.close()

# 23.Write a program to count number of lines, words, and characters in a file.
with open("data.txt", "r") as f:
    text = f.read()
    print("Lines:", len(text.split("\n")))
    print("Words:", len(text.split()))
    print("Characters:", len(text))

# 24.Write a program to copy contents from one file to another.
with open("source.txt", "r") as s, open("dest.txt", "w") as d:
    d.write(s.read())

# 25.Write a program to append text to an existing file.
with open("data.txt", "a") as f:
    f.write("\nNew line added.")

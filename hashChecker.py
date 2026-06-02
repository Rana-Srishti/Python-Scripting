import hashlib

x = hashlib.sha512("Ajaika@12".encode()).hexdigest()

print(x)

mypswd = "Ajaika@12aldjbnf"

if x == hashlib.sha512(mypswd.encode()).hexdigest():
    print("true")
else:
    print("False")

x = hashlib.scrypt("Ajaika@12".encode()).hexdigest()
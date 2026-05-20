import json

def  lire_product():

 f = open( "products.json", "r")
 data = f.read()
 f.close()
 return json.loads(data)

def ajouter_aupanier():
3
 f = open("products.json", "w")
 f.write (json.dump(data, indent=4))
 f.close()

def  retire_products():
 data = lire()
 data.append({"nom": input("Nom: "), "age": input("Age: ")})
 save(data)

def show():
 print(lire())

def 
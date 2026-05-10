import json
def  ajouter():
    try:
        with open("file.json","r") as f:
          etud= json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
          etud=[]
    nom = input("enter your name : ")
    age = int(input("enter your age : "))
    dic={"nom":nom,"age":age}
    etud.append(dic)

    with open("file.json","w") as f:
        json.dump(etud,f,indent=2)
def affiche():
    try:
     with open("file.json","r") as f:
       etud= json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
       print("dont have data")
       return
    for et in etud:
       print(f"nom : {et['nom']} age : {et['age']}")
def supprimer():
   try:
      with open("file.json","r") as f:
         etud= json.load(f)
   except (FileNotFoundError, json.JSONDecodeError):
      print("melaf rirmwjod ow farir")
   nom = input("enter the name to delete : ")
   etud = [ et for et in etud if et["nom"] != nom]
   with open("file.json","w") as f:
      json.dump(etud,f,indent=2)
      print("deleted")
      return
   print("name not found")


def main(): 
 while True:
  i = input (f"[0]ajouter\n[1]affiche\n[2]supprimer\n[3]quite\n-->")  
  if i == "0": 
   ajouter()
  if i == "1": 
   affiche()
  if i == "2":
     supprimer()
  if i == "3" :
    break


if __name__ == "__main__":
   main()
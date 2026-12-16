import os, json
from utils import store_object, load_index, save_index

def init():
    if os.path.exists(".minigit"):
        print("Depozitul exista deja")
        return
    os.makedirs(".minigit/objects")
    os.makedirs(".minigit/commits")
    os.makedirs(".minigit/refs/heads")

    with open(".minigit/HEAD", "w") as f:
        f.write("refs/heads/main")
    with open(".minigit/refs/heads/main", "w") as f:
        f.write("")
    with open(".minigit/index.json") as f:
        json.dump({},f)

    print("Depozit gol creadt in .minigit/")

def add(path):
    if not os.path.exists(".minigit"):
        print("Nu exista depozit, ruleaza intai init")
        return

    path=os.path.normpath(path)
    index=load_index

    if os.path.isfile(path):
        with open(path, "rb") as f:
            data=f.read()
        index[path]=store_object(data)
        print("Adaugat: ", path)
    elif path is index:
        del index[path]
        print("Stergere integistrata: ", path)
    else:
        print("Fisierul nu exista si nu e tracked: ", path)

    save_index(index)

    print("Depozit gol creadt in .minigit/")


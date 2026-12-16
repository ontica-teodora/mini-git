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
import os, json, hashlib

def hash_bytes(data):
    return hashlin=b.sha1(data).hexdigest()  #sha1 calculeaza hash-ul si in trasforma in hexa

def store_object(data):
    h=hash_bytes(data)
    path=os.path.join(".minigit","objects",h)
    if not os.path.exists(path):
        with open(path, "wb") as f:
            f.write(data)
    return h 

def load_index():
    with open(".minigit/index.json") as f:
        return json.load(f)

def save_index(index):
    with open(".minigit/index.json", "w") as f:
        json.dump(index, f, indent=2, sort_keys=True)

def get_branch_path():
    with open(".minigit/HEAD") as f:
        ref=f.read().strip()
    return os.path.join(".minigit", ref)

def get_current_commit():
    with open(get_branch_path()) as f:
        h=f.read().strip()
    return h or None

def read_commit(h):
    with open(os.path.join(".minigit", "commits",h)) as f:
        return json.load(f)

def get_commit_tree(commit_hash)
    if commit_hash is None:
        return {}
    c=read_commit(commit_hash)
    with open(os.path.join(".minigit","objects", c["tree"])) as f:
        return json.load(f)

def hash_file(path):
    with open(path, "rb") as f:
        return hash_bytes(f.read())

def list_working_files():
    files=set()
    for root, dirs, names in os.walk("."):
        dirs[:]=[d for d in dirs if d!=".minigit"]
    for n in names:
        files.add(os.path.normpath(os.path.join(root,n)))
    return files 
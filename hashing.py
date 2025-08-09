import os
import hashlib
import json

def getFilePaths(): 
    watchedFiles = getFileNames("watched")
    watchedFilesPaths = []
    for file in watchedFiles:
        path = os.path.join("watched", file)
        full_path = os.path.abspath(path)
        watchedFilesPaths.append(full_path)
    return watchedFilesPaths

def hashFile(filePath):
    with open(filePath,'rb') as f:
        binaryContent = f.read()
        hash = hashlib.sha256(binaryContent).hexdigest()
    return hash

def getFileNames(directory):
    return os.listdir(directory)

def getHashedFilesAsDict():
    hashFileDict = {}
    hashes = [hashFile(file) for file in getFilePaths()]
    paths = getFilePaths()
    for i in range(len(paths)):
        hashFileDict[paths[i]] = hashes[i]
    return hashFileDict

def saveHashesToJson(hashes):
    dict = getHashedFilesAsDict()
    with open('hashes.json','w') as h:
        json.dump(dict, h, indent = 4)
    
def loadHashesFromJson():
    with open('hashes.json','r') as f:
        return json.load(f)
    
def compareHashes(old,new):
    old_files = set(old.keys())
    new_files = set(new.keys())
    added_files = new_files - old_files
    deleted_files = old_files - new_files
    modified_files = set()

    for file in old_files & new_files:
        if old[file] != new[file]:
            modified_files.add(file)
    
    return {
        "Added" : list(added_files),
        "Deleted": list(deleted_files),
        "Modified" : list(modified_files)
    }
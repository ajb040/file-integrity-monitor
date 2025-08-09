import os
import hashlib
import json
from hashing import loadHashesFromJson,getHashedFilesAsDict,compareHashes,saveHashesToJson


def main():
    old_hashes = loadHashesFromJson()
    new_hashes = getHashedFilesAsDict()

    changes = compareHashes(old_hashes,new_hashes)

    print("Changes in Current Folder")
    print(f"Added files:    {changes['Added']}")
    print(f"Deleted files:    {changes['Deleted']}")
    print(f"Modified files:    {changes['Modified']}")

    saveHashesToJson(new_hashes)


if __name__ == "__main__":
    main()
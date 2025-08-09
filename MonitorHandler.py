import watchdog
from hashing import *
from watchdog.events import FileSystemEventHandler

class MonitorHandler(FileSystemEventHandler):
    def on_modified(self,event):
        print(f"Changed file: {event.src_path}")
        new_hash = hashFile(event.src_path)
        print(f"New hash: {new_hash}")
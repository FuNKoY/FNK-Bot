import os
import datetime

VERSION = "1.0.0"

def get_last_modified():
    project_dir = os.path.dirname(os.path.dirname(__file__))
    latest_time = 0
    for root, dirs, files in os.walk(project_dir):
        if '.venv' in root or '__pycache__' in root:
            continue
        for file in files:
            if file.endswith('.py'):
                file_path = os.path.join(root, file)
                try:
                    mtime = os.path.getmtime(file_path)
                    if mtime > latest_time:
                        latest_time = mtime
                except:
                    pass
    if latest_time == 0:
        return "неизвестно"
    return datetime.datetime.fromtimestamp(latest_time).strftime("%d.%m.%Y")
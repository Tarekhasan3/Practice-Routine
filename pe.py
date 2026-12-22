import os 
import shutil
os.makedirs("Password Manager", exist_ok=True)
shutil.move("Master.txt","Password Manager/Master.txt")
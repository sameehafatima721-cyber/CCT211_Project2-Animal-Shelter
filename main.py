"""
main.py
Animal Shelter
Zeina Douglas & Sameeha Fatima

The main program that runs all the classes
"""

# importing the classes
import tkinter as tk
from data_manager import DataManager
from shelter_app import ShelterApp 

# starting the app
if __name__ == "__main__":
    root = tk.Tk()
    data_manager = DataManager()
    app = ShelterApp(root, data_manager)
    root.mainloop()

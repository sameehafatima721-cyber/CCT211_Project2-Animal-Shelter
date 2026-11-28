"""
stats_window.py
Animal Shelter

Draws bar graphs according to the statistics and displays them on the window
Sameeha Fatima & Zeina Douglas
"""

import tkinter as tk
import matplotlib.pyplot as plt

# list that contains the options the users can choose
CHART_CHOICES = ["Animals by Species", "Animals by Status", "Animals by Vaccination"]

# creating the class
class StatsWindow:

    def __init__(self, parent, data_manager):

        self.parent = parent
        self.data_manager = data_manager

        # creating the statistics window
        self.window = tk.Toplevel(parent)
        self.window.title("Shelter Statistics")
        self.window.resizable(0, 0)

        # creating the interface
        self.make_widgets()

    # making the dropdown menu and the buttons
    def make_widgets(self):
        pass

    # checks which chart is picked in the dropdown and draws that one
    def show_chart(self):
        pass

    # draws the chart based on how many animals there are of each species
    def draw_animal_by_species(self):
       pass

    # draws the chart of how many animals there are of each status
    def draw_animal_by_status(self):
        pass

    # draws the chart of how many animals there are of each vaccination
    def draw_animal_by_vaccination(self):
        pass

"""
stats_window.py
Animal Shelter
Sameeha Fatima & Zeina Douglas

Draws bar graphs according to the statistics and displays them on the window
"""

import tkinter as tk
import matplotlib.pyplot as plt
from animal import *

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

        # the chart picked in the dropdown starts on the first choice
        self.choice = tk.StringVar()
        self.choice.set(CHART_CHOICES[0])

        # creating the interface
        self.make_widgets()

    # making the dropdown menu and the buttons
    def make_widgets(self):
        window = self.window

        # dropdown menu
        choice_label = tk.Label(window, text="Choose a chart")
        choice_label.grid(row=0, column=0, padx=10, pady=10, sticky="w")
        choice_menu = tk.OptionMenu(window, self.choice, *CHART_CHOICES)
        choice_menu.grid(row=0, column=1, padx=10, pady=10, sticky="we")

        # show and close buttons
        show_button = tk.Button(window, text="Show chart", command=self.show_chart)
        show_button.grid(row=1, column=0, padx=10, pady=10)
        close_button = tk.Button(window, text="Close", command=window.destroy)
        close_button.grid(row=1, column=1, padx=10, pady=10)

    # checks which chart is picked in the dropdown and draws that one
    def show_chart(self):
        choice = self.choice.get()

        if choice == "Animals by Species":
            self.draw_animal_by_species()
        elif choice == "Animals by Status":
            self.draw_animal_by_status()
        else:
            self.draw_animal_by_vaccination()

    # draws the chart based on how many animals there are of each species
    def draw_animal_by_species(self):

        # getting all the animals from dataManager class
        animals = self.data_manager.get_all()

        # counting the animals by their species
        species_counts = {}

        for species in SPECIES:
            species_counts[species] = 0

        for animal in animals:
            species_counts[animal.species] += 1

        # drawing the chart
        plt.figure(figsize=(8, 5))
        plt.bar(species_counts.keys(), species_counts.values())
        plt.title("Animals by Species")
        plt.ylabel("Number of Animals")
        plt.xticks(rotation=20)

        # making sure y has whole numbers and not decimals
        num = 0
        for count in species_counts.values():
            if count > num:
                num = count
        plt.yticks(list(range(num + 1)))

        plt.show()

    # draws the chart of how many animals there are of each status
    def draw_animal_by_status(self):

        # getting all the animals from dataManager class
        animals = self.data_manager.get_all()

        # counting the animals by their status
        status_counts = {}

        for status in STATUSES:
            status_counts[status] = 0

        for animal in animals:
            status_counts[animal.status] += 1

        # drawing the chart
        plt.figure(figsize=(8, 5))
        plt.bar(status_counts.keys(), status_counts.values())
        plt.title("Animals by Status")
        plt.ylabel("Number of Animals")

        # making sure y has whole numbers and not decimals
        num = 0
        for count in status_counts.values():
            if count > num:
                num = count
        plt.yticks(list(range(num + 1)))

        plt.show()


    # draws the chart of how many animals there are of each vaccination
    def draw_animal_by_vaccination(self):

        # getting all the animals from dataManager class
        animals = self.data_manager.get_all()

        # counting the animals by their vaccination
        vaccination_counts = {}

        for vaccination in VACCINATION:
            vaccination_counts[vaccination] = 0

        for animal in animals:
            vaccination_counts[animal.vaccination] += 1

        # drawing the chart
        plt.figure(figsize=(8, 5))
        plt.bar(vaccination_counts.keys(), vaccination_counts.values())
        plt.title("Animals by Vaccination")
        plt.ylabel("Number of Animals")

        # making sure y has whole numbers and not decimals
        num = 0
        for count in vaccination_counts.values():
            if count > num:
                num = count
        plt.yticks(list(range(num + 1)))

        plt.show()

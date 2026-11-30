"""
animal_form.py
AnimalShelter
Zeina Douglas & Sameeha Fatima

The window where the user adds a new animal or edits an old one.
"""

import tkinter as tk
import tkinter.scrolledtext as st
import tkinter.messagebox as mb
from animal import *


class AnimalForm:

    def __init__(self, parent, data_manager, refresh_list, animal = None):
        self.data_manager = data_manager
        self.refresh_list = refresh_list
        self.animal = animal

        # making the form have a top level window
        self.window = tk.Toplevel(parent)

        # creating an appropraite title based on animal amount
        if animal is None:
            self.window.title("Add Animal")
        else:
            self.window.title("Edit Animal")
        self.window.resizable(0, 0)

        # every data in the form gets a text container which will all be kept in one dictionary
        self.data = {}
        self.data["Name"] = tk.StringVar()
        self.data["Species"] = tk.StringVar()
        self.data["Age"] = tk.StringVar()
        self.data["Weight"] = tk.StringVar()
        self.data["Weight unit"] = tk.StringVar()
        self.data["Intake date"] = tk.StringVar()
        self.data["Status"] = tk.StringVar()
        self.data["Vaccination"] = tk.StringVar()
        
        # the dropdowns start on their first choice
        self.data["Species"].set(SPECIES[0])
        self.data["Weight unit"].set(WEIGHT_UNITS[0])
        self.data["Status"].set(STATUSES[0])
        self.data["Vaccination"].set(VACCINATION[0])

        # make widgets
        self.make_widgets()

        # fill out the form if editing
        if animal is not None:
            self.fill_form()


    # making all the widgets needed for the form
    def make_widgets(self):
        window = self.window

        # name
        name_label = tk.Label(window, text="Name")
        name_label.grid(row=0, column=0, padx=10, pady=5, sticky="w")
        name_entry = tk.Entry(window, width=30, textvariable=self.data["Name"])
        name_entry.grid(row=0, column=1, padx=10, pady=5, sticky="we")

        # species
        species_label = tk.Label(window, text="Species")
        species_label.grid(row=1, column=0, padx=10, pady=5, sticky="w")
        species_menu = tk.OptionMenu(window, self.data["Species"], *SPECIES)
        species_menu.grid(row=1, column=1, padx=10, pady=5, sticky="we")

        # age
        age_label = tk.Label(window, text="Age (yrs)")
        age_label.grid(row=2, column=0, padx=10, pady=5, sticky="w")
        age_entry = tk.Entry(window, width=30, textvariable=self.data["Age"])
        age_entry.grid(row=2, column=1, padx=10, pady=5, sticky="we")

        # weight
        weight_label = tk.Label(window, text="Weight")
        weight_label.grid(row=3, column=0, padx=10, pady=5, sticky="w")
        weight_entry = tk.Entry(window, width=30, textvariable=self.data["Weight"])
        weight_entry.grid(row=3, column=1, padx=10, pady=5, sticky="we")
        unit_menu = tk.OptionMenu(window, self.data["Weight unit"], *WEIGHT_UNITS)
        unit_menu.grid(row=3, column=2, padx=10, pady=5, sticky="we")

        # intake date
        date_label = tk.Label(window, text="Intake date (YYYY-MM-DD)")
        date_label.grid(row=4, column=0, padx=10, pady=5, sticky="w")
        date_entry = tk.Entry(window, width=30, textvariable=self.data["Intake date"])
        date_entry.grid(row=4, column=1, padx=10, pady=5, sticky="we")

        # status
        status_label = tk.Label(window, text="Status")
        status_label.grid(row=5, column=0, padx=10, pady=5, sticky="w")
        status_menu = tk.OptionMenu(window, self.data["Status"], *STATUSES)
        status_menu.grid(row=5, column=1, padx=10, pady=5, sticky="we")

        # vaccination
        vacc_label = tk.Label(window, text="Vaccination")
        vacc_label.grid(row=6, column=0, padx=10, pady=5, sticky="w")
        vacc_menu = tk.OptionMenu(window, self.data["Vaccination"], *VACCINATION)
        vacc_menu.grid(row=6, column=1, padx=10, pady=5, sticky="we")

        # notes
        notes_label = tk.Label(window, text="Notes")
        notes_label.grid(row=7, column=0, padx=10, pady=5, sticky="w")
        self.notes_text = st.ScrolledText(window, wrap=tk.WORD, width=40, height=10) # (num2 in works cited)
        self.notes_text.grid(row=8, column=0, columnspan=3, padx=10, pady=5, sticky="we")

        # save and cancel buttons 
        save_button = tk.Button(window, text="Save", command=self.save_animal)
        save_button.grid(row=9, column=0, padx=10, pady=10)
        cancel_button = tk.Button(window, text="Cancel", command=window.destroy)
        cancel_button.grid(row=9, column=1, padx=10, pady=10)


    # puts the animal being edited into the boxes filled and its used for when the user edits
    def fill_form(self):
        self.data["Name"].set(self.animal.name)
        self.data["Species"].set(self.animal.species)
        self.data["Age"].set(self.animal.age)
        self.data["Weight"].set(self.animal.weight)
        self.data["Weight unit"].set(self.animal.weight_unit)
        self.data["Intake date"].set(self.animal.intake_date)
        self.data["Status"].set(self.animal.status)
        self.data["Vaccination"].set(self.animal.vaccination)
        self.notes_text.insert(tk.INSERT, self.animal.notes) # (num2 in works cited)


    # saves the animal, refreshes the list, and then closes the form
    def save_animal(self):
        # stops here if anything in the form is filled out wrong
        if not self.check_form():
            return

        # getting everything the user typed or selected from the dropdown menu options
        name = self.data["Name"].get()
        species = self.data["Species"].get()
        age = int(self.data["Age"].get())
        weight = float(self.data["Weight"].get())
        weight_unit = self.data["Weight unit"].get()
        intake_date = self.data["Intake date"].get()
        status = self.data["Status"].get()
        vaccination = self.data["Vaccination"].get()
        notes = self.notes_text.get("1.0", tk.END) # (num3 in works cited)

        # a new animal has no id yet, so it starts as none
        new_animal = Animal(None, name, species, age, weight, weight_unit, 
                            intake_date, status, vaccination, notes)

        if self.animal is None: # the form was opened without an animal, so adds a new one
            self.data_manager.add_animal(new_animal)

        else: # when user is editing an animal, it keeps the id it already had
            new_animal.animal_id = self.animal.animal_id
            self.data_manager.update_animal(new_animal)

        # the main window redraws its list, then this form closes
        self.refresh_list()
        self.window.destroy()


    # checks if the users input is valid and returns true if yes and false if not with an error message showing
    def check_form(self):
        # name cant be empty
        if self.data["Name"].get() == "":
            mb.showerror("Missing name", "Please enter the animal's name.")
            return False

        # age has to be a whole number 
        if not self.data["Age"].get().isdigit():
            mb.showerror("Invalid age", "Age must be a whole number.")
            return False

        # weight has to be a number above 0
        try:
            weight = float(self.data["Weight"].get())
        except ValueError:
            mb.showerror("Invalid weight", "Weight must be a number.")
            return False
        if weight <= 0:
            mb.showerror("Invalid weight", "Weight must be more than 0.")
            return False

        # the date has to look like YYYY-MM-DD (only months 1-12 and days 1-31 )
        date = self.data["Intake date"].get()
        year = date[0:4]
        month = date[5:7]
        day = date[8:10]

        # it has to be 10 characters long with a - after the year and month
        if len(date) != 10 or date[4] != "-" or date[7] != "-":
            mb.showerror("Invalid date", "Intake date must follow YYYY-MM-DD.")
            return False

        # the year, month and day all have to be numbers
        if not year.isdigit() or not month.isdigit() or not day.isdigit():
            mb.showerror("Invalid date", "Intake date must follow YYYY-MM-DD.")
            return False

        # the month has to be 1-12 and the day 1-31
        if int(month) < 1 or int(month) > 12:
            mb.showerror("Invalid date", "The month must be between 01 and 12.")
            return False
        
        if int(day) < 1 or int(day) > 31:
            mb.showerror("Invalid date", "The day must be between 01 and 31.")
            return False

        # everything passed
        return True

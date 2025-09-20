# Author: Akila Mavindu Wijerama
# Date: 23.11.2024
# Student ID: 20241303
import csv


def validate_date_input():
    """
    Validates and retrieves date input.
    """
    while True:
        try:
            day = int(input("Please enter the day of the survey in the format dd: "))
            if not 1 <= day <= 31:
                print("Out of range - values must be in the range 1 and 31")
            else:
                break
        except ValueError:
            print("Integer Required")

    while True:
        try:
            month = int(input("Please enter the month of the survey in the format MM: "))
            if not 1 <= month <= 12:
                print("Out of range - values must be in the range 1 to 12")
            else:
                break
        except ValueError:
            print("Integer Required")

    while True:
        try:
            year = int(input("Please enter the year of the survey in the format YYYY: "))
            if not 2000 <= year <= 2024:
                print("Out of range - values must range from 2000 and 2024.")
            else:
                break
        except ValueError:
            print("Integer Required")

    return day, month, year


def process_file(file_name):
    """Processes the CSV file to calculate the required metrics and prepare data for the histogram."""
    try:
        with open(file_name, 'r') as file:
            reader = csv.reader(file)
            header = next(reader)

            hourly_data = {}
            junctions = set()

            for row in reader:
                junction = row[0]
                time = row[2]
                hour = int(time.split(':')[0])
                junctions.add(junction)

                if junction not in hourly_data:
                    hourly_data[junction] = {}
                if hour not in hourly_data[junction]:
                    hourly_data[junction][hour] = 0
                hourly_data[junction][hour] += 1

            return hourly_data, list(junctions)
    except FileNotFoundError:
        print("File not found. Please ensure the file exists.")
        return {}, []

def validate_file_location(days, months, years):
        file_name = f"traffic_data{days:02d}{months:02d}{years}.csv"
        output_file_name = "traffic_report.txt"
        try:
            with open(file_name, 'r') as file_location, open(output_file_name, 'a') as output_file:
                reader = csv.reader(file_location)
                rows = [row for row in reader if row[1]]  # Read all rows into a list
                # Total number of vehicles
                vehicle_type = [row[8] for row in rows[1:]]  # Extract vehicle type from column 8
                total_elements = len(vehicle_type)

                # Total number of trucks
                trucks = vehicle_type.count('Truck')

                # Total number of electric vehicles
                electric_hybrid = [row[9] for row in rows[1:] if len(row) > 9]  # Extract electric status from column 9
                total_electric_vehicles = electric_hybrid.count('True')

                # Total number of two-wheeled vehicles
                two_wheeled_types = ['Bicycle', 'Motorcycle', 'Scooter']
                total_two_wheeled = sum(vehicle_type.count(wheel) for wheel in two_wheeled_types)

                # Count vehicles at a specific junction
                junction_name_column = 0
                direction_column = 4
                vehicle_type_column = 8

                junction_name_column = 0
                direction_column = 4
                vehicle_type_column = 8

                total_buses_north = sum(1 for row in rows[1:] if
                                        row[junction_name_column] == 'Elm Avenue/Rabbit Road' and row[
                                            direction_column] == 'N' and row[vehicle_type_column] == 'Buss')

                # total number of vehicles passing through both junctions without turning left or right
                direction_column_in = 3
                direction_column_out = 4
                total_straiht = sum(1 for row in rows[1:] if row[direction_column_in] == row[direction_column_out])

                # Truck Percentage
                truck_percentage = ((trucks / total_elements) * 100)
                rounding = round(truck_percentage)

                # Bicycles per hour
                bicycles = vehicle_type.count('Bicycle')
                bicycles_perhour = int(bicycles / 24)

                # Speed Check
                junction_maxspeed = 6
                real_speed = 7
                highspeed_check = sum(1 for row in rows[1:] if int(row[junction_maxspeed]) < int(row[real_speed]))

                # Total Number of Vehicles through specific junction
                junction_name_column = [row[0] for row in rows[1:] if len(row) > 0]
                elm_vehilcles = junction_name_column.count('Elm Avenue/Rabbit Road')
                han_vehicles = junction_name_column.count('Hanley Highway/Westway')

                # Scooter Percentage
                junction_name_column = 0
                vehicle_type_column = 8
                elm_scooters = sum(1 for row in rows[1:] if
                                   row[junction_name_column] == 'Elm Avenue/Rabbit Road' and row[
                                       vehicle_type_column] == 'Scooter')
                scooter_percentage = round((elm_scooters / elm_vehilcles) * 100)

                # Hour Counting
                # SOURCE : W3Schools , geekforgeeks.org , chatgpt
                target_junction = "Hanley Highway/Westway"
                junction_name_column = 0
                time_of_day_column = 2

                # dictionary SOURCE : YouTube(BroCode)
                hourly_counts = {}

                # Process rows manually
                for row in rows[1:]:  # Skip the header row
                    if len(row) <= max(junction_name_column, time_of_day_column):
                        continue  # Skip rows that don't have enough columns

                    # Check if the row corresponds to the target junction
                    if row[junction_name_column] == target_junction:
                        time = row[time_of_day_column]
                        hour = time.split(':')[0]  # Extract the hour (e.g., "14")

                        # Update the hourly count
                        if hour in hourly_counts:
                            hourly_counts[hour] += 1
                        else:
                            hourly_counts[hour] = 1

                # Find the hour with the most vehicles
                busiest_hour = None
                max_count = 0

                for hour, count in hourly_counts.items():
                    if count > max_count:
                        max_count = count
                        busiest_hour = int(hour)

                # rainy hours
                # SOURCE : geeksforgeeks.org , YouTube(BroCode) ,
                rain_conditions = ["Heavy Rain", "Light Rain"]

                # Initialize a set to track unique rainy hours
                rainy_hours = set()

                # Open and read the file
                with open(file_name, 'r') as file_location:  # without openening file it shows file closed error

                    header = file_location.readline().strip().split(',')

                    # Find the column indices
                    time_index = header.index("timeOfDay")  # Replace "Time" with the actual header for time
                    weather_index = header.index(
                        "Weather_Conditions")  # Replace "Weather" with the actual header for weather

                    # Process each row
                    for line in file_location:

                        # Split the row into columns
                        row = line.strip().split(',')

                        # Ensure the row has enough columns
                        if len(row) > max(2, 5):
                            # Extract the time and weather data
                            time = row[2]
                            weather = row[5]

                            # Check if the weather condition indicates rain
                            if weather.strip() in rain_conditions:
                                # Extract the hour from the time column
                                hour = time.split(':')[0]  # Get the hour part (e.g., "14" from "14:30:00")

                                rainy_hours.add(hour)  # Add the hour to the set

                # Calculate the total number of rainy hours
                total_rainy_hours = len(rainy_hours)

                def print_and_write(message):
                    print(message)
                    output_file.write(message + '\n')  # Write to file and append

                print_and_write(f"data file selected is {file_name}")
                print_and_write(
                    f"The total number of vehicles passing through all junctions for the selected date is {total_elements}")
                print_and_write(
                    f"The total number of trucks passing through all junctions for the selected date is {trucks}")
                print_and_write(
                    f"The total number of electric vehicles passing through all junctions for the selected date is {total_electric_vehicles}")
                print_and_write(
                    f"The number of two-wheeled vehicles passing through all junctions for the selected date is {total_two_wheeled}")
                print_and_write(
                    f"The total number of buses leaving Elm Avenue/Rabbit Road junction heading north is {total_buses_north}")
                print_and_write(
                    f"The total number of vehicles passing through both junctions without turning left or right is {total_straiht}")
                print_and_write(
                    f"The percentage of all vehicles recorded that are Trucks for the selected date is {rounding} %")
                print_and_write(f"The average number Bicycles per hour for the selected date is {bicycles_perhour}")
                print_and_write(
                    f"The total number of vehicles recorded as over the speed limit for the selected date is {highspeed_check}")
                print_and_write(
                    f"The total number of vehicles recorded through only Elm Avenue/Rabbit Road junction for the selected date: {elm_vehilcles}")
                print_and_write(
                    f"The total number of vehicles recorded through only Hanley Highway/Westway junction for the selected date: {han_vehicles}")
                print_and_write(f"{scooter_percentage} % of vehicles through Elm Avenue/Rabbit Road that are Scooters ")
                if busiest_hour:
                    print_and_write(
                        f"The number of vehicles recorded in the peak (busiest) hour on Hanley Highway/Westway is {max_count} ")
                    print_and_write(
                        f"The most vehicles through Hanley Highway/Westway were recorded between {busiest_hour}:00 and {busiest_hour + 1}:00 ")
                print_and_write(f"The total number of hours of rain is: {total_rainy_hours}")
                print_and_write(' ')
                print_and_write(
                    "*********************************************************************************************************************")
                print_and_write(' ')
                print(f"Output has been saved to {output_file_name} check on file directory")
        except FileNotFoundError:
            print("File Not Found")
            with open(output_file_name, 'w') as output_file:
                output_file.write("File Not Found\n")

from histogram import HistogramApp # getting histogram

class MultiCSVProcessor:
    def __init__(self):
        """
        Initializes the MultiCSVProcessor class with necessary attributes.
        """
        self.hourly_data = None  # To store hourly data from the CSV
        self.junctions = None  # To store junction data
        self.selected_date = None  # To store the selected date

    def load_csv_file(self):
        """
        Loads a CSV file and processes its data.
        """
        day, month, year = validate_date_input()
        file_name = f"traffic_data{day:02d}{month:02d}{year}.csv"

        try:
            # Simulate file processing logic (replace with actual processing logic)
            self.hourly_data, self.junctions = process_file(file_name)

            if self.hourly_data:
                self.selected_date = f"{day:02d}/{month:02d}/{year}"
                validate_file_location(day, month, year)

                # Pass the handle_user_interaction method as a callback
                app = HistogramApp(self.hourly_data, self.junctions, self.selected_date, self.handle_user_interaction)
                app.run()
            else:
                print("No data available for the selected date.")

        except FileNotFoundError:
            print(f"File {file_name} not found. Please ensure the file exists.")

    def clear_previous_data(self):
        """
        Clears data from the previous run to process a new dataset.
        """
        self.hourly_data = None
        self.junctions = None
        self.selected_date = None
        print("Previous data cleared.")

    def handle_user_interaction(self):
        """
        Handles user input for continuing or quitting the program.
        """
        while True:
            user_input = input("Enter 'Y' to load a new dataset or 'N' to quit: ").strip().upper()
            if user_input == 'Y':
                print("Clearing previous data and loading a new dataset...")

                self.clear_previous_data()
                self.load_csv_file()
                break
            elif user_input == 'N':
                print("Exiting program...")
                break
            else:
                print("Invalid input. Please enter 'Y' or 'N'.")

def main():
    """Main execution flow."""
    controller = MultiCSVProcessor()
    controller.load_csv_file()

if __name__ == "__main__":
    main()


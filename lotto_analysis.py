# -*- coding: utf-8 -*-
import pandas as pd
from collections import Counter

def get_weekday(date_str):
    """Converts a date string to a weekday (0=Monday, 6=Sunday)."""
    return pd.to_datetime(date_str, dayfirst=True).weekday()

def lotto_analysis():
    """
    Analyzes historical lottery data to find the most frequent ("Hot")
    and least recently drawn ("Overdue") numbers for a given day of the week.

    The script prompts the user to choose between Wednesday and Sunday for the analysis.

    Data Formatting Instructions:
    - The historical data should be in a CSV file named 'lotto_data.csv'.
    - The CSV file must have a header.
    - The date column must be named 'Datum'.
    - The columns for the lottery numbers must be named 'Zahl 1', 'Zahl 2', etc.
    """

    try:
        # Load the historical data from the CSV file
        data = pd.read_csv('lotto_data.csv', sep=';')
    except FileNotFoundError:
        print("Error: 'lotto_data.csv' not found.")
        print("Please create the CSV file with the historical data.")
        return

    # User input for the day of the week
    while True:
        day_choice = input("Analyse für Mittwoch oder Sonntag? (m/s): ").lower()
        if day_choice in ['m', 's']:
            break
        else:
            print("Ungültige Eingabe. Bitte 'm' für Mittwoch oder 's' für Sonntag eingeben.")

    day_code = 2 if day_choice == 'm' else 6  # 2=Wednesday, 6=Sunday

    # Filter the data for the selected day
    data['Wochentag'] = data['Datum'].apply(get_weekday)
    day_specific_data = data[data['Wochentag'] == day_code].copy()

    if day_specific_data.empty:
        print(f"Keine Ziehungen für den ausgewählten Wochentag gefunden.")
        return

    # Extract all numbers from the filtered data
    number_columns = [f'Zahl {i}' for i in range(1, 7)]
    all_numbers = day_specific_data[number_columns].values.flatten()

    # Calculate "Hot Numbers"
    number_counts = Counter(all_numbers)
    hot_numbers = number_counts.most_common(6)

    print(f"\n--- Top 6 'Heiße Zahlen' am {'Mittwoch' if day_code == 2 else 'Sonntag'} ---")
    for number, count in hot_numbers:
        print(f"Zahl {number}: {count} Mal gezogen")

    # Convert 'Datum' to datetime objects once for efficiency
    day_specific_data['Datum'] = pd.to_datetime(day_specific_data['Datum'], dayfirst=True)

    # Sort the data by date in descending order to find the last draw
    day_specific_data = day_specific_data.sort_values(by='Datum', ascending=False)

    # Efficiently calculate "Overdue Numbers" using vectorized operations
    melted_data = day_specific_data.melt(
        id_vars=['Datum'],
        value_vars=number_columns,
        value_name='Number'
    )

    # Since data is sorted by date descending, the first occurrence is the last draw
    last_drawn_df = melted_data.drop_duplicates(subset='Number', keep='first')

    # Create a map of Number -> Last Drawn Date
    last_drawn_map = pd.Series(last_drawn_df.Datum.values, index=last_drawn_df.Number).to_dict()

    # Identify and add numbers that were never drawn
    all_possible_numbers = set(range(1, 46))
    drawn_numbers = set(last_drawn_map.keys())
    never_drawn = all_possible_numbers - drawn_numbers
    for num in never_drawn:
        last_drawn_map[num] = pd.Timestamp.min  # Use Timestamp.min for sorting

    # Sort the overdue numbers by their last drawn date (oldest first)
    sorted_overdue = sorted(last_drawn_map.items(), key=lambda item: item[1])

    print(f"\n--- 'Überfällige Zahlen' am {'Mittwoch' if day_code == 2 else 'Sonntag'} ---")
    print("(Die am längsten nicht mehr gezogenen Zahlen)")
    for number, date in sorted_overdue[:6]:
        date_str = date.strftime('%d.%m.%Y') if date != pd.Timestamp.min else 'Nie gezogen'
        print(f"Zahl {number}: Zuletzt gezogen am {date_str}")


if __name__ == '__main__':
    lotto_analysis()

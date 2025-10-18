import pandas as pd

# Read the CSV file
input_file = '/Users/alanyang/Desktop/Pokemon Recognizer/pokemon_data.csv'  # Replace with your input CSV file path
output_file = '/Users/alanyang/Desktop/Pokemon Recognizer/pokemon_labels.csv'  # Replace with your desired output CSV file path

# Load the CSV into a DataFrame
df = pd.read_csv(input_file)

# Modify the first column by appending '.png' to each value, formatting with leading zeros if necessary
df.columns = ['img', 'label']
df.iloc[:, 0] = df.iloc[:, 0].apply(lambda x: f'{int(x):03}.png')

# Save the modified DataFrame back to a CSV file
df.to_csv(output_file, index=False)

print(f'Modified CSV has been saved to {output_file}')

import requests
import os

# Function to generate URLs and download images
def download_pokemon_images(start, end, download_path):
    base_url = 'https://www.pokemon.com/static-assets/content-assets/cms2/img/pokedex/full/'
    
    # Create download directory if it doesn't exist
    if not os.path.exists(download_path):
        os.makedirs(download_path)
    
    for number in range(start, end + 1):
        img_number = f'{number:03}'  # Format number with leading zeros (e.g., 001, 010, 100)
        img_url = f'{base_url}{img_number}.png'
        
        try:
            # Get the image content
            img_data = requests.get(img_url).content

            # Construct the image name and save it
            img_name = os.path.join(download_path, f'{img_number}.png')
            with open(img_name, 'wb') as handler:
                handler.write(img_data)
            print(f"Downloaded {img_name}")
        except Exception as e:
            print(f"Failed to download image {img_number}: {e}")

# Range of Pokémon numbers to download
start_number = 1
end_number = 1025
# Path to save the images
download_path = '/Users/alanyang/Desktop/Pokemon Recognizer/image_dataset'

# Call the function to download images
download_pokemon_images(start_number, end_number, download_path)

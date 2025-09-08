import requests
import os
from urllib.parse import urlparse

def main():
    """
    Main function to run the Ubuntu Image Fetcher.
    Prompts the user for a URL, downloads the image, and saves it.
    """
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")
    
    # Get URL from the user
    url = input("Please enter the image URL: ")
    
    try:
        # 1. Create the directory if it doesn't exist
        # Using exist_ok=True prevents an error if the directory is already there.
        # This embodies the principle of being prepared and not failing on trivial matters.
        os.makedirs("Fetched_Images", exist_ok=True)
        
        # 2. Fetch the image from the community of the web
        # We set a timeout to respect that connections may not last forever.
        print("Connecting to the community...")
        response = requests.get(url, timeout=10)
        
        # Check if the request was successful (e.g., not a 404 Not Found)
        # This is a respectful way to handle resources that may no longer be available.
        response.raise_for_status()
        
        # 3. Extract a filename from the URL
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)
        
        # If the URL doesn't have a clear filename, we provide a default.
        if not filename:
            # Check content type for a better extension
            content_type = response.headers.get('content-type')
            if content_type and 'image' in content_type:
                extension = content_type.split('/')[-1]
                filename = f"downloaded_image.{extension}"
            else:
                filename = "downloaded_image.jpg" # Fallback
            
        # 4. Save the image to our local collection
        filepath = os.path.join("Fetched_Images", filename)
        
        # We open the file in binary write mode ('wb') to save the image data correctly.
        with open(filepath, 'wb') as f:
            f.write(response.content)
            
        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")
        print("\nConnection strengthened. Community enriched.")
        
    except requests.exceptions.Timeout:
        print("✗ Connection timed out. The resource took too long to respond.")
    except requests.exceptions.HTTPError as e:
        print(f"✗ HTTP Error: Could not retrieve the image. Status code: {e.response.status_code}")
    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error: Could not connect to the URL. {e}")
    except Exception as e:
        print(f"✗ An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()
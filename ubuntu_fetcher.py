import requests
import os
from urllib.parse import urlparse
import hashlib

def get_filename_from_url(url):
    """Extract a filename from the URL or generate one if missing."""
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)
    
    if not filename:
        filename = "downloaded_image.jpg"
    
    return filename

def generate_unique_filename(filename):
    """Prevent duplicate overwrites by appending a counter if needed."""
    base, ext = os.path.splitext(filename)
    counter = 1
    new_filename = filename
    
    while os.path.exists(os.path.join("Fetched_Images", new_filename)):
        new_filename = f"{base}_{counter}{ext}"
        counter += 1
    
    return new_filename

def fetch_and_save_image(url):
    """Fetch an image from the web and save it to the Fetched_Images folder."""
    try:
        # Make directory if it doesn’t exist
        os.makedirs("Fetched_Images", exist_ok=True)

        # Fetch the image
        response = requests.get(url, timeout=10, headers={"User-Agent": "UbuntuFetcher/1.0"})
        response.raise_for_status()  # Raise error for bad HTTP responses

        # Check content type to ensure it’s an image
        content_type = response.headers.get("Content-Type", "")
        if not content_type.startswith("image/"):
            print(f"✗ Skipped: URL does not contain an image ({content_type})")
            return

        # Extract filename or generate one
        filename = get_filename_from_url(url)
        filename = generate_unique_filename(filename)

        # Save the image
        filepath = os.path.join("Fetched_Images", filename)
        with open(filepath, 'wb') as f:
            f.write(response.content)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error: {e}")
    except Exception as e:
        print(f"✗ An error occurred: {e}")

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    urls = input("Please enter image URL(s) (comma-separated for multiple): ").split(",")

    for url in [u.strip() for u in urls if u.strip()]:
        fetch_and_save_image(url)

    print("\nConnection strengthened. Community enriched.")

if __name__ == "__main__":
    main()

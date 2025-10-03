import requests
import os
from urllib.parse import urlparse

def fetch_image(url):
    """Fetch an image from a given URL and save it into Fetched_Images directory."""
    try:
        # Ensure directory exists
        os.makedirs("Fetched_Images", exist_ok=True)

        # Fetch image
        response = requests.get(url, timeout=10, stream=True)
        response.raise_for_status()  # Check HTTP errors

        # ---- Precautions when fetching ----
        content_type = response.headers.get("Content-Type", "")
        if not content_type.startswith("image/"):
            print(f"Skipping {url} (not an image, content-type: {content_type})")
            return

        # Limit file size (example: max 5MB to protect resources)
        max_size = 5 * 1024 * 1024
        content_length = response.headers.get("Content-Length")
        if content_length and int(content_length) > max_size:
            print(f"Skipping {url} (file too large: {int(content_length)/1024/1024:.2f} MB)")
            return

        # Extract filename or generate one
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path) or "downloaded_image.jpg"
        filepath = os.path.join("Fetched_Images", filename)

        # Prevent duplicates
        if os.path.exists(filepath):
            print(f"Image already exists: {filename}, skipping download.")
            return

        # Save image in binary chunks
        with open(filepath, 'wb') as f:
            for chunk in response.iter_content(1024):
                f.write(chunk)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error: {e}")
    except Exception as e:
        print(f"✗ An error occurred: {e}")


def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    # Multiple URLs, comma-separated
    urls = input("Please enter one or more image URLs (comma-separated): ").split(",")

    for url in urls:
        url = url.strip()
        if url:   # Skip empty input
            fetch_image(url)

    print("\nConnection strengthened. Community enriched.")


if __name__ == "__main__":
    main()

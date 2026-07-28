import os
import sys
import pandas as pd
import gdown

# Add project root to sys.path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def download_data(file_id: str, output_path: str) -> None:
    """Downloads a file from Google Drive using gdown."""
    print(f"Downloading dataset from Google Drive (ID: {file_id})...")
    
    # Ensure the directory exists
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    # Download the file
    url = f"https://drive.google.com/uc?id={file_id}"
    gdown.download(url, output_path, quiet=False)
    print(f"Download complete. File saved to {output_path}")

def load_data(file_path: str) -> pd.DataFrame:
    """Loads the CSV file into a pandas DataFrame."""
    print(f"Loading data from {file_path}...")
    try:
        df = pd.read_csv(file_path)
        print("Data loaded successfully.")
        return df
    except Exception as e:
        print(f"Error loading data: {e}")
        return pd.DataFrame()

def main():
    """Main function to run the data loader pipeline."""
    project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    output_dir = os.path.join(project_root, 'data')
    output_path = os.path.join(output_dir, 'raw_food_delivery_data.csv')
    file_id = '1ln_YbLXHZjah8c-zgrT_zacnfSwTB9ZE'

    # 1 & 2. Download and save
    download_data(file_id, output_path)

    # 3. Load data
    df = load_data(output_path)

    if not df.empty:
        # 4. Print basic shape and schema info
        print("\n--- Dataset Info ---")
        print(f"Shape: {df.shape[0]} rows, {df.shape[1]} columns")
        print("\n--- Schema ---")
        print(df.dtypes)
        print("\n--- Preview ---")
        print(df.head())

if __name__ == '__main__':
    main()

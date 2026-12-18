import pandas as pd

def load_data(file_path):
    """Load data from a CSV file."""
    try:
        df = pd.read_csv(file_path)
        print("Data loaded successfully!")
        return df
    except Exception as e:
        print("Error loading data:", e)
        return None

def clean_data(df):
    """Clean the data."""
    print("\n--- Cleaning Data ---")
    print("Initial Shape:", df.shape)

    print("\nHandling Missing Values...")
    df = df.dropna()  # Drop rows with missing values
    print("After Dropping Missing Values:", df.shape)

    print("\nRemoving Duplicates...")
    df = df.drop_duplicates()
    print("After Removing Duplicates:", df.shape)

    return df

def save_data(df, output_path):
    """Save the cleaned data to a new CSV file."""
    try:
        df.to_csv(output_path, index=False)
        print(f"Cleaned data saved to {output_path}")
    except Exception as e:
        print("Error saving data:", e)

def main():
    print("Welcome to the Data Cleaner Tool!")
    

    input_file = input("Enter the path to your CSV file: ")
    df = load_data(input_file)
    if df is None:
        return
 
    print("\n--- Initial Data ---")
    print(df.head())
    
    df = clean_data(df)
    
    output_file = input("\nEnter the path to save the cleaned CSV file: ")
    save_data(df, output_file)
    
if __name__ == "__main__":
    main()


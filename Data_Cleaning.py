import pandas as pd

def clean_hotel_data(file_path):
    df = pd.read_csv(file_path)
    print(" Dataset loaded successfully!")
    print("Initial shape:", df.shape)

    df.drop_duplicates(inplace=True)
    print(" Duplicates removed!")

    for col in df.columns:
        if df[col].isnull().sum() > 0:
            most_probable_value = df[col].mode()[0]
            df[col].fillna(most_probable_value, inplace=True)

    cleaned_file = "cleaned_hotel_booking.csv"
    df.to_csv(cleaned_file, index=False)
    print(" Cleaned data saved as:", cleaned_file)
    print("Final shape:", df.shape)
    return df

if __name__ == "__main__":
    clean_hotel_data("hotel_bookings.csv")
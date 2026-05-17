import pandas as pd


def load_and_clean_data(filepath):

    # Load CSV
    df = pd.read_csv(filepath)

    # Create revenue column
    df['revenue'] = df['transaction_qty'] * df['unit_price']

    # Create fake date sequence
    df['date'] = pd.date_range(
        start='2025-01-01',
        periods=len(df),
        freq='D'
    )

    # Convert transaction time
    df['transaction_time'] = pd.to_datetime(
        df['transaction_time'],
        format='%H:%M:%S'
    ).dt.time

    # Extract hour
    df['hour'] = pd.to_datetime(
        df['transaction_time'].astype(str)
    ).dt.hour

    # Remove missing values
    df = df.dropna()

    return df
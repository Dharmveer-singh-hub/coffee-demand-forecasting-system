import pandas as pd


def create_features(df):

    # Group by fake date
    daily_sales = df.groupby('date')['revenue'].sum().reset_index()

    # Rename columns
    daily_sales.columns = ['date', 'revenue']

    # Lag feature
    daily_sales['lag_1'] = daily_sales['revenue'].shift(1)

    # Rolling average
    daily_sales['rolling_mean_3'] = (
        daily_sales['revenue']
        .rolling(3)
        .mean()
    )

    # Drop NaN values
    daily_sales = daily_sales.dropna()

    return daily_sales
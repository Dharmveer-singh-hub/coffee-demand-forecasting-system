from src.data_preprocessing import load_and_clean_data
from src.feature_engineering import create_features
from src.forecasting import train_prophet_model


def main():
    df = load_and_clean_data('data/coffee_sales.csv')

    df = create_features(df)

    forecast = train_prophet_model(df)

    print(forecast.head())


if __name__ == '__main__':
    main()
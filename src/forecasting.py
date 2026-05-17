
from prophet import Prophet


def train_prophet_model(df):

    prophet_df = df.rename(columns={
        'date': 'ds',
        'revenue': 'y'
    })

    model = Prophet()

    model.fit(prophet_df)

    future = model.make_future_dataframe(periods=7)

    forecast = model.predict(future)

    return forecast[['ds', 'yhat', 'yhat_lower', 'yhat_upper']]
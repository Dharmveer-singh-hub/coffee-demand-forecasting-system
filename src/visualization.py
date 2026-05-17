import matplotlib.pyplot as plt


def plot_sales(df):

    plt.figure(figsize=(10,5))

    plt.plot(df['date'], df['revenue'])

    plt.title('Daily Revenue Trend')

    plt.xlabel('Date')

    plt.ylabel('Revenue')

    plt.show()
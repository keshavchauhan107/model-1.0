import csv
import random
import time
import logging
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from datetime import datetime


logging.basicConfig(
    filename='app.log', # The file to save logs to
    level=logging.INFO, # The minimum level of messages to log
    format='%(asctime)s - %(levelname)s - %(message)s',
    filemode='w'
)

def get_random_stock_action():
    stock_actions = ['Sell', 'Hold', 'Buy']
    return random.choice(stock_actions)

# buy=0
# sell=0
# hold=0

# for i in range(10000):
#     action = get_random_stock_action()
#     if action == 'Buy':
#         buy += 1
#     elif action == 'Sell':
#         sell += 1
#     elif action == 'Hold':
#         hold += 1
# print(f"Buy: {buy}, Sell: {sell}, Hold: {hold}")


def csv_to_json_and_iterate(file_path):
    data = []
    with open(file_path, 'r', newline='') as csvfile:
      csv_reader = csv.DictReader(csvfile)
      for row in csv_reader:
        data.append(row)
    
    return data
file_name = 'HDFCBANK.csv'
data=csv_to_json_and_iterate(file_name)

availableStocks=0
money=1000000
index=0
stocksToBuy=100
priceOnDay=[]

while(money>0 and index<5306):
    action = get_random_stock_action()
    if action == 'Buy':
        moneyStockBuyed=int(stocksToBuy*float(data[index]['Open']))
        if(moneyStockBuyed>money):
            if(availableStocks!=0):
                continue
            break
        money-=moneyStockBuyed
        availableStocks+=stocksToBuy
        logging.info(f"operation:{action}-money:{money}-Available Stocks-{availableStocks}")
    elif action == 'Sell':
        moneyStockSell=int(availableStocks*float(data[index]['VWAP']))
        money+=moneyStockSell
        availableStocks=0
        logging.info(f"operation:{action}-money:{money}")
    elif action == 'Hold':
        logging.info(f"operation:{action}")
    if(index==5305):
        moneyStockSell=int(availableStocks*float(data[index]['VWAP']))
        money+=moneyStockSell
        availableStocks=0
        logging.info(f"operation:{action}-money:{money}-Final")
    priceOnDay.append({"date":data[index]['Date'],"Money":money+availableStocks*float(data[index]['VWAP'])})
    index=index+1
    # time.sleep(1)


def create_and_save_chart(data_points, file_name='stock_value_chart.png'):
    """
    Creates a line chart from a list of data points and saves it to a file.

    Args:
        data_points (list): A list of dictionaries, where each dictionary
                            has 'date' and 'Money' keys.
                            Example: [{"date": "2023-01-01", "Money": 1000}, ...]
        file_name (str): The name of the file to save the chart to.
    """
    # 1. Extract the dates and money values into separate lists.
    # We use a list comprehension for a clean and efficient way to do this.
    dates = [point['date'] for point in data_points]
    money_values = [point['Money'] for point in data_points]

    # 2. Convert the date strings to a proper datetime object for better plotting.
    # This ensures Matplotlib understands the dates correctly.
    # It assumes the date is a string in 'YYYY-MM-DD' format.
    dates_converted = [datetime.strptime(date_str, '%Y-%m-%d') for date_str in dates]

    # 3. Create the plot
    plt.style.use('seaborn-v0_8-whitegrid') # Use a clean, modern style
    fig, ax = plt.subplots(figsize=(10, 6)) # Create a figure and axes object

    # Plot the data
    ax.plot(dates_converted, money_values, marker='o', linestyle='-', color='b', label='Portfolio Value')

    # 4. Add labels, a title, and a legend for clarity
    ax.set_title("Portfolio Value Over Time", fontsize=16, fontweight='bold')
    ax.set_xlabel("Date", fontsize=12)
    ax.set_ylabel("Total Money ($)", fontsize=12)
    ax.legend()

    # 5. Format the x-axis to make the dates more readable
    # This is a good practice for time-series data to avoid overlapping labels.
    ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m-%d'))
    plt.xticks(rotation=45) # Rotate the date labels for better visibility
    plt.tight_layout() # Adjust plot parameters for a tight layout

    # 6. Save the chart to a file
    # The dpi (dots per inch) setting ensures a high-quality image.
    plt.savefig(file_name, dpi=300)
    print(f"Chart saved successfully as '{file_name}'")

create_and_save_chart(priceOnDay)



import pandas as pd
from matplotlib import pyplot as plt

# read the CSV file into a pandas DataFrame
path = '/home/tvc/Documents/plot_docs/pixxelC1_test_m1.csv'
# df = pd.read_csv(path)
# plot the data
columns = ['date_time','t1_d', 't2_d', 't3_d', 't4_d', 't5_d', 't6_d', 't7_d', 't8_d', 't9_d', 't10_d', 't11_d', 't12_d', 't13_d', 't14_d', 't15_d', 't16_d', 'set_temp', 'cur_temp']


# plt.rcParams["figure.figsize"] = [7.00, 3.50]
# plt.rcParams["figure.autolayout"] = True
# columns = ["Name", "Marks"]
df = pd.read_csv(path , usecols=columns)
print("Contents in csv file:", df)
for col in columns:
    plt.plot(df.date_time, col)
plt.show()

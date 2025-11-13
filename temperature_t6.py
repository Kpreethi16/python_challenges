import pandas as pd


temperatures = [22.4, 21.8, 23.0, 22.1, 21.9, 22.5, 23.3]
temp_series = pd.Series(temperatures)
# convert Celsius to Fahrenheit
fahrenheit_series = temp_series * 9/5 + 32
print(fahrenheit_series)
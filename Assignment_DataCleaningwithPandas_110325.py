import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

#%% Importing Data
flights_data = pd.read_csv('flights.csv')
flights_data.head(10)
weather_data_pd = pd.read_csv('weather.csv')
weather_data_np = weather_data_pd.to_numpy()
#%% Pandas Data Filtering/Sorting Question Answering
#use flights_data

#Question 1 How many flights were there from JFK to SLC? Int
q_1 = ((flights_data['origin'] == 'JFK') & (flights_data['dest'] == 'SLC')).sum()
print(q_1)

#Question 2 How many airlines fly to SLC? Should be int
# flights_data.groupby('dest')['carrier'].nunique()
q_2 = flights_data.loc[flights_data['dest'] == 'SLC', 'carrier'].nunique()
print(q_2)

#Question 3 What is the average arrival delay for flights to RDU? float
# flights_data.loc[flights_data['dest'] == 'RDU', flights_data['arr_delay'] < 0]
# filtered_data = flights_data[(flights_data['dest'] == 'RDU') & (flights_data['arr_delay'] is not None)]
# flights_data.loc[flights_data['dest'] == 'RDU', 'arr_delay'].describe()
# flights_data.groupby('dest')['arr_time'].mean()
filtered_data = flights_data[flights_data['dest'] == 'RDU']
q_3 = filtered_data['arr_delay'].mean()
print(q_3)

#Question 4 What proportion of flights to SEA come from the two NYC airports (LGA and JFK)?  float
q_4 = ((flights_data['origin'].isin(['LGA','JFK'])) & (flights_data['dest'] == 'SEA')).sum() / (flights_data['dest'] == 'SEA').sum()
print(q_4)

#Question 5 Which date has the largest average depature delay? Pd slice with date and float
#please make date a column. Preferred format is 2013/1/1 (y/m/d)
flights_data['date'] = pd.to_datetime(flights_data[['year', 'month', 'day']])
group_data = flights_data.groupby('date')['dep_delay'].mean().reset_index()
group_data.columns = ['date', 'avg_dep_delay']
q_5 = group_data[group_data['avg_dep_delay'] == group_data['avg_dep_delay'].max()]
print(q_5)

#Question 6 Which date has the largest average arrival delay? pd slice with date and float
group_data2 = flights_data.groupby('date')['arr_delay'].mean().reset_index()
group_data2.columns = ['date', 'avg_arr_delay']
q_6 = group_data2[group_data2['avg_arr_delay'] == group_data2['avg_arr_delay'].max()]
print(q_6)

#Question 7 Which flight departing LGA or JFK in 2013 flew the fastest? pd slice with tailnumber and speed
#speed = distance/airtime
filtered_data2 = flights_data[(flights_data['year'] == 2013) & (flights_data['origin'].isin(['LGA','JFK']))].dropna().drop(['year', 'month', 'day', 'dep_time', 'dep_delay', 'arr_time', 'arr_delay', 'carrier', 'hour', 'minute', 'date'], axis=1)
filtered_data2['speed'] = filtered_data2['distance'] / filtered_data2['air_time']
q_6 = filtered_data2[filtered_data2['speed'] == filtered_data2['speed'].max()]
print(q_6)

#Question 8 Replace all nans in the weather pd dataframe with 0s. Pd with no nans
import numpy as np

df = weather_data_pd.replace(np.nan, 0)
q_9 = df.isna().sum()
print(q_9)

#%% Numpy Data Filtering/Sorting Question Answering
#Use weather_data_np
#Question 9 How many observations were made in Feburary? Int

q_9 = len(weather_data_np[weather_data_np[:, 3] == 2])
print(q_9)

#Question 10 What was the mean for humidity in February? Float

arr = weather_data_np[weather_data_np[:, 3] == 2]
q_10 = arr[:,8].mean()
print(q_10)

#Question 11 What was the std for humidity in February? Float
arr = weather_data_np[weather_data_np[:, 3] == 2]
q_11 = arr[:,8].std()
print(q_11)

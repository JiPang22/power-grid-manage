import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

df = pd.read_csv('data/power_usage_sample.csv')

df['timestamp'] = pd.to_datetime(df['timestamp'])
df = df.sort_values('timestamp')

df['ma'] = df['load'].rolling(12).mean()

plt.figure(figsize=(12,6))
plt.plot(df['timestamp'], df['load'], alpha=0.3)
plt.plot(df['timestamp'], df['ma'])

plt.gca().xaxis.set_major_formatter(mdates.DateFormatter('%m-%d %H:%M'))

plt.xlabel('Time')
plt.ylabel('Load')

plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig('output.png')1

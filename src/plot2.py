import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

df = pd.read_csv('data/rawdata.csv', encoding='cp949')

minute_cols = [col for col in df.columns if '분' in col]

df_long = df.melt(
    id_vars=['거래일', '시간'],
    value_vars=minute_cols,
    var_name='minute',
    value_name='load'
)

df_long['minute'] = df_long['minute'].str.replace('분', '').astype(int)

df_long['timestamp'] = pd.to_datetime(df_long['거래일']) \
    + pd.to_timedelta(df_long['시간'], unit='h') \
    + pd.to_timedelta(df_long['minute'], unit='m')

df_long = df_long.sort_values('timestamp')

df_long['ma'] = df_long['load'].rolling(12).mean()
df_long['diff'] = df_long['load'].diff()

plt.figure(figsize=(12,6))
plt.plot(df_long['timestamp'], df_long['load'], alpha=0.3)
plt.plot(df_long['timestamp'], df_long['ma'])

plt.gca().xaxis.set_major_formatter(mdates.DateFormatter('%m-%d %H:%M'))

plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig('output_5min_ma.png')

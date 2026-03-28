# =========================
# 파일명: src/preprocess.py
# =========================

import pandas as pd

# =========================
# 1. 데이터 로드
# =========================
df = pd.read_csv('data/rawdata.csv', encoding='cp949')

# =========================
# 2. 가로 → 세로 변환 (melt)
# =========================
minute_cols = [col for col in df.columns if '분' in col]

df = df.melt(
    id_vars=['거래일', '시간'],
    value_vars=minute_cols,
    var_name='minute',
    value_name='load'
)

# =========================
# 3. 분(minute) 숫자 변환
# =========================
df['minute'] = df['minute'].str.replace('분', '').astype(int)

# =========================
# 4. timestamp 생성 (날짜 + 시 + 분)
# =========================
df['timestamp'] = pd.to_datetime(df['거래일']) \
    + pd.to_timedelta(df['시간'], unit='h') \
    + pd.to_timedelta(df['minute'], unit='m')

# =========================
# 5. 시간 기준 정렬
# =========================
df = df.sort_values('timestamp')

# =========================
# 6. 시간 feature 생성
# =========================
df['hour'] = df['timestamp'].dt.hour
df['dayofweek'] = df['timestamp'].dt.dayofweek

# =========================
# 7. lag feature (과거 값)
# =========================
df['lag_1'] = df['load'].shift(1)
df['lag_12'] = df['load'].shift(12)    # 1시간 전
df['lag_288'] = df['load'].shift(288)  # 하루 전

# =========================
# 8. rolling feature (평균 흐름)
# =========================
df['ma_12'] = df['load'].rolling(12).mean()     # 1시간 평균
df['ma_288'] = df['load'].rolling(288).mean()   # 하루 평균

# =========================
# 9. 결측값 제거
# =========================
df = df.dropna()

# =========================
# 10. 전처리 결과 저장
# =========================
df.to_csv('data/processed.csv', index=False)

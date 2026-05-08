import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df_a = pd.read_json('heart_failure_a.json')
df_b = pd.read_json('heart_failure_b.json')
df = pd.merge(df_a, df_b, on='person_id', how='inner')
dropped_num = (len(df_a) - len(df)) + (len(df_b) - len(df))

st.title("Heart Failure 분석 대시보드")
st.write(f"병합 후 사라진 데이터 수: **{dropped_num}개**")

st.subheader("1. 박출계수와 나이의 상관관계")
a = sns.jointplot(df, x='ejection_fraction', y='age', hue='DEATH_EVENT')
st.pyplot(a.figure)

st.subheader("2. 사망 여부와 혈소판 수치 (흡연 여부 선택)")
smoking_option = st.radio("흡연 여부", options=[0, 1], format_func=lambda x: "비흡연" if x == 0 else "흡연")
df_filtered = df[df['smoking'] == smoking_option]

fig, ax = plt.subplots()
sns.violinplot(data=df_filtered, x='DEATH_EVENT', y='platelets', ax=ax)
st.pyplot(fig)

st.subheader("3. Time 분포 (심박출 범위 필터)")
ef_min = int(df['ejection_fraction'].min())
ef_max = int(df['ejection_fraction'].max())
ef_range = st.slider("심박출(ejection_fraction) 범위", ef_min, ef_max, (ef_min, ef_max))

df_sliced = df[(df['ejection_fraction'] >= ef_range[0]) & (df['ejection_fraction'] <= ef_range[1])]

fig2, ax2 = plt.subplots()
sns.histplot(df_sliced, x='time', bins=20, hue='DEATH_EVENT', ax=ax2)
st.pyplot(fig2)
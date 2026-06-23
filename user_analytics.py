import streamlit as st
import mysql.connector
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(page_title="Media Streaming Dashboard", layout="wide")
st.title("Дашборд аналитики стримингового сервиса")

def run_query(query):
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="1234",
        database="media_streaming"
    )
    df = pd.read_sql(query, conn)
    conn.close()
    return df

st.subheader("Топ-10 исполнителей по времени прослушивания")
query_artists = """
    SELECT t.artist_name, SUM(s.playback_duration_sec) / 3600 AS total_hours
    FROM StreamLogs s
    JOIN Tracks t ON s.track_id = t.track_id
    GROUP BY t.artist_name
    ORDER BY total_hours DESC LIMIT 10;
"""
df_artists = run_query(query_artists)

fig1, ax1 = plt.subplots(figsize=(10, 4))
sns.barplot(data=df_artists, x="total_hours", y="artist_name", ax=ax1, palette="viridis")
ax1.set_xlabel("Общее время (в часах)")
ax1.set_ylabel("Исполнитель")
st.pyplot(fig1)


st.subheader("Нагрузка на сервер: Активность пользователей в течение 24 часов")
query_hours = """
    SELECT HOUR(timestamp) AS hour, COUNT(log_id) AS stream_count
    FROM StreamLogs
    GROUP BY HOUR(timestamp)
    ORDER BY hour;
"""
df_hours = run_query(query_hours)

fig2, ax2 = plt.subplots(figsize=(10, 4))
sns.lineplot(data=df_hours, x="hour", y="stream_count", marker="o", color="b", ax=ax2)
ax2.set_xticks(range(0, 24))
ax2.set_xlabel("Час суток")
ax2.set_ylabel("Количество стримов")
ax2.grid(True, linestyle="--", alpha=0.6)
st.pyplot(fig2)


st.subheader("Популярность типов устройств")
query_devices = """
    SELECT device_type, COUNT(log_id) AS count
    FROM StreamLogs
    GROUP BY device_type;
"""
df_devices = run_query(query_devices)

fig3, ax3 = plt.subplots(figsize=(6, 6))
ax3.pie(df_devices["count"], labels=df_devices["device_type"], autopct='%1.1f%%', startangle=90,
        colors=["#ff9999","#66b3ff","#99ff99","#mcc6ff"])
ax3.axis('equal')
st.pyplot(fig3)
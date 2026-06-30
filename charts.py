import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import sqlite3
import os

os.makedirs('charts', exist_ok=True)
conn = sqlite3.connect('data/traffic.db')

# ── Chart 1: Fatalities by Time of Day ──────────────────────────
tod = pd.read_sql_query("""
    SELECT TIME_OF_DAY, SUM(FATALS) AS Total_Fatalities
    FROM crashes WHERE TIME_OF_DAY != 'Unknown'
    GROUP BY TIME_OF_DAY ORDER BY Total_Fatalities DESC
""", conn)

order = ['Morning Rush (6-9am)', 'Midday (10am-2pm)', 'Afternoon Rush (3-6pm)',
         'Evening (7-10pm)', 'Late Night (11pm-2am)', 'Early Morning (3-5am)']
tod = tod.set_index('TIME_OF_DAY').reindex(order).reset_index()

colors = ['#ef5350' if v > 7000 else '#1565c0' for v in tod['Total_Fatalities']]
fig, ax = plt.subplots(figsize=(12, 5))
bars = ax.bar(tod['TIME_OF_DAY'], tod['Total_Fatalities'], color=colors)
ax.set_title('U.S. Traffic Fatalities by Time of Day (FARS 2024)', fontsize=13, fontweight='bold')
ax.set_ylabel('Total Fatalities', fontsize=12)
ax.set_xlabel('')
plt.xticks(rotation=20, ha='right')
for bar, val in zip(bars, tod['Total_Fatalities']):
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 50,
            f'{val:,}', ha='center', fontsize=9, fontweight='bold')
plt.tight_layout()
plt.savefig('charts/fatalities_by_time.png', dpi=150)
plt.close()
print("Chart 1 saved.")

# ── Chart 2: Fatalities by Weather ──────────────────────────────
weather = pd.read_sql_query("""
    SELECT WEATHERNAME AS Weather, SUM(FATALS) AS Total_Fatalities
    FROM crashes WHERE WEATHERNAME != 'Unknown'
    GROUP BY WEATHERNAME ORDER BY Total_Fatalities DESC
""", conn)

fig, ax = plt.subplots(figsize=(10, 5))
colors2 = ['#1565c0'] * len(weather)
bars = ax.bar(weather['Weather'], weather['Total_Fatalities'], color=colors2)
ax.set_title('U.S. Traffic Fatalities by Weather Condition (FARS 2024)', fontsize=13, fontweight='bold')
ax.set_ylabel('Total Fatalities', fontsize=12)
for bar, val in zip(bars, weather['Total_Fatalities']):
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 80,
            f'{val:,}', ha='center', fontsize=9, fontweight='bold')
plt.tight_layout()
plt.savefig('charts/fatalities_by_weather.png', dpi=150)
plt.close()
print("Chart 2 saved.")

# ── Chart 3: Top 10 States ───────────────────────────────────────
states = pd.read_sql_query("""
    SELECT STATENAME AS State, SUM(FATALS) AS Total_Fatalities
    FROM crashes GROUP BY STATENAME
    ORDER BY Total_Fatalities DESC LIMIT 10
""", conn)

colors3 = ['#d32f2f' if s == 'Pennsylvania' else '#1565c0' for s in states['State']]
fig, ax = plt.subplots(figsize=(12, 5))
bars = ax.barh(states['State'][::-1], states['Total_Fatalities'][::-1], color=colors3[::-1])
ax.set_title('Top 10 States by Traffic Fatalities (FARS 2024)', fontsize=13, fontweight='bold')
ax.set_xlabel('Total Fatalities', fontsize=12)
for bar, val in zip(bars, states['Total_Fatalities'][::-1]):
    ax.text(bar.get_width() + 20, bar.get_y() + bar.get_height()/2,
            f'{val:,}', va='center', fontsize=9, fontweight='bold')
pa_patch = mpatches.Patch(color='#d32f2f', label='Pennsylvania')
ax.legend(handles=[pa_patch])
plt.tight_layout()
plt.savefig('charts/top_states.png', dpi=150)
plt.close()
print("Chart 3 saved.")

# ── Chart 4: Rural vs Urban + Lighting side by side ─────────────
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5))

# Rural vs Urban pie
rural_urban = pd.read_sql_query("""
    SELECT RUR_URBNAME AS Area, SUM(FATALS) AS Total_Fatalities
    FROM crashes WHERE RUR_URBNAME != 'Unknown'
    GROUP BY RUR_URBNAME ORDER BY Total_Fatalities DESC
""", conn)
ax1.pie(rural_urban['Total_Fatalities'], labels=rural_urban['Area'],
        autopct='%1.1f%%', colors=['#1565c0', '#90caf9'], startangle=90,
        textprops={'fontsize': 12})
ax1.set_title('Fatalities: Urban vs Rural (FARS 2024)', fontsize=12, fontweight='bold')

# Lighting bar
lighting = pd.read_sql_query("""
    SELECT LGT_CONDNAME AS Lighting, SUM(FATALS) AS Total_Fatalities
    FROM crashes WHERE LGT_CONDNAME NOT IN ('Unknown', 'Other')
    GROUP BY LGT_CONDNAME ORDER BY Total_Fatalities DESC
""", conn)
short_labels = [l.replace(' - ', '\n') for l in lighting['Lighting']]
colors4 = ['#1565c0' if 'Daylight' in l else '#ef5350' for l in lighting['Lighting']]
bars = ax2.bar(short_labels, lighting['Total_Fatalities'], color=colors4)
ax2.set_title('Fatalities by Lighting Condition (FARS 2024)', fontsize=12, fontweight='bold')
ax2.set_ylabel('Total Fatalities', fontsize=11)
for bar, val in zip(bars, lighting['Total_Fatalities']):
    ax2.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 80,
             f'{val:,}', ha='center', fontsize=8, fontweight='bold')
plt.tight_layout()
plt.savefig('charts/rural_urban_lighting.png', dpi=150)
plt.close()
print("Chart 4 saved.")

conn.close()
print("\nAll 4 charts saved to /charts folder.")

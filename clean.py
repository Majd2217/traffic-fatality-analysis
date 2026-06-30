import pandas as pd
import sqlite3

df = pd.read_csv('data/accident.csv')

# Keep only the columns we need
cols = [
    'ST_CASE', 'STATENAME', 'YEAR', 'MONTH', 'MONTHNAME',
    'DAY_WEEKNAME', 'HOUR', 'HOURNAME',
    'WEATHERNAME', 'LGT_CONDNAME', 'ROUTENAME',
    'RUR_URBNAME', 'FATALS', 'LATITUDE', 'LONGITUD'
]
df = df[cols].copy()

# Clean weather — group minor categories
df['WEATHERNAME'] = df['WEATHERNAME'].replace({
    'Reported as Unknown': 'Unknown',
    'Not Reported': 'Unknown',
    'Severe Crosswinds': 'Other',
    'Sleet or Hail': 'Other',
    'Freezing Rain or Drizzle': 'Other',
    'Blowing Sand, Soil, Dirt': 'Other',
    'Blowing Snow': 'Snow',
})

# Clean lighting
df['LGT_CONDNAME'] = df['LGT_CONDNAME'].replace({
    'Dark - Unknown Lighting': 'Dark - Not Lighted',
    'Reported as Unknown': 'Unknown',
    'Not Reported': 'Unknown',
})

# Clean route
df['ROUTENAME'] = df['ROUTENAME'].replace({
    'Unknown/Not Reported': 'Unknown',
})

# Clean rural/urban
df['RUR_URBNAME'] = df['RUR_URBNAME'].replace({
    'Not Reported': 'Unknown',
    'TrafficWay Not in State Inventory': 'Unknown',
    'Trafficway Not in State Inventory': 'Unknown',
    'Unknown': 'Unknown',
})

# Add time of day bucket
def time_bucket(hour):
    if 6 <= hour <= 9: return 'Morning Rush (6-9am)'
    elif 10 <= hour <= 14: return 'Midday (10am-2pm)'
    elif 15 <= hour <= 18: return 'Afternoon Rush (3-6pm)'
    elif 19 <= hour <= 22: return 'Evening (7-10pm)'
    elif hour >= 23 or hour <= 2: return 'Late Night (11pm-2am)'
    else: return 'Early Morning (3-5am)'

df['TIME_OF_DAY'] = df['HOUR'].apply(lambda h: time_bucket(h) if h <= 24 else 'Unknown')

# Drop bad coordinates
df = df[(df['LATITUDE'] < 90) & (df['LONGITUD'] < 0)]

print("Clean rows:", len(df))
print("Total fatalities:", df['FATALS'].sum())
print("States covered:", df['STATENAME'].nunique())

# Save to SQLite
conn = sqlite3.connect('data/traffic.db')
df.to_sql('crashes', conn, if_exists='replace', index=False)
conn.close()
print("Saved to data/traffic.db")

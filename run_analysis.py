import sqlite3
import pandas as pd

conn = sqlite3.connect('data/traffic.db')

queries = {
    "Fatalities by Weather Condition": """
        SELECT WEATHERNAME AS Weather,
               COUNT(*) AS Crashes,
               SUM(FATALS) AS Total_Fatalities,
               ROUND(AVG(FATALS), 3) AS Avg_Fatals_Per_Crash
        FROM crashes
        WHERE WEATHERNAME != 'Unknown'
        GROUP BY WEATHERNAME
        ORDER BY Total_Fatalities DESC
    """,
    "Fatalities by Time of Day": """
        SELECT TIME_OF_DAY,
               COUNT(*) AS Crashes,
               SUM(FATALS) AS Total_Fatalities,
               ROUND(100.0 * COUNT(*) / (SELECT COUNT(*) FROM crashes), 1) AS Pct_of_All_Crashes
        FROM crashes
        WHERE TIME_OF_DAY != 'Unknown'
        GROUP BY TIME_OF_DAY
        ORDER BY Total_Fatalities DESC
    """,
    "Fatalities by Road Type": """
        SELECT ROUTENAME AS Road_Type,
               COUNT(*) AS Crashes,
               SUM(FATALS) AS Total_Fatalities,
               ROUND(AVG(FATALS), 3) AS Avg_Fatals_Per_Crash
        FROM crashes
        WHERE ROUTENAME != 'Unknown'
        GROUP BY ROUTENAME
        ORDER BY Total_Fatalities DESC
    """,
    "Fatalities by Lighting Condition": """
        SELECT LGT_CONDNAME AS Lighting,
               COUNT(*) AS Crashes,
               SUM(FATALS) AS Total_Fatalities,
               ROUND(AVG(FATALS), 3) AS Avg_Fatals_Per_Crash
        FROM crashes
        WHERE LGT_CONDNAME != 'Unknown'
        GROUP BY LGT_CONDNAME
        ORDER BY Total_Fatalities DESC
    """,
    "Top 10 States by Fatalities": """
        SELECT STATENAME AS State,
               COUNT(*) AS Crashes,
               SUM(FATALS) AS Total_Fatalities
        FROM crashes
        GROUP BY STATENAME
        ORDER BY Total_Fatalities DESC
        LIMIT 10
    """,
    "Rural vs Urban": """
        SELECT RUR_URBNAME AS Area_Type,
               COUNT(*) AS Crashes,
               SUM(FATALS) AS Total_Fatalities,
               ROUND(100.0 * SUM(FATALS) / (SELECT SUM(FATALS) FROM crashes WHERE RUR_URBNAME != 'Unknown'), 1) AS Pct_of_Fatalities
        FROM crashes
        WHERE RUR_URBNAME != 'Unknown'
        GROUP BY RUR_URBNAME
        ORDER BY Total_Fatalities DESC
    """
}

for title, query in queries.items():
    print(f"\n{'='*60}")
    print(f"  {title}")
    print('='*60)
    result = pd.read_sql_query(query, conn)
    print(result.to_string(index=False))

conn.close()

import pandas as pd
import os

# Define the 12 key historical events
events_data = [
    {"Date": "1990-08-02", "Event": "Gulf War Begins", "Category": "Conflict", "Brief Market Context": "Iraq's invasion of Kuwait disrupted Gulf supply, triggering a rapid price spike."},
    {"Date": "2001-09-11", "Event": "9/11 Terrorist Attacks", "Category": "Geopolitical", "Brief Market Context": "Drastic fall in global aviation demand; structural change in security."},
    {"Date": "2008-09-15", "Event": "Lehman Brothers Collapse", "Category": "Economic", "Brief Market Context": "Triggered the Global Financial Crisis, leading to rapid global demand destruction."},
    {"Date": "2011-03-15", "Event": "Arab Spring Outbreak", "Category": "Conflict", "Brief Market Context": "Widespread Middle East protests raised regional risk premiums."},
    {"Date": "2014-11-27", "Event": "OPEC Thanksgiving Meeting", "Category": "OPEC Policy", "Brief Market Context": "OPEC chose not to cut output despite a global supply glut, causing a price crash."},
    {"Date": "2016-11-30", "Event": "Vienna OPEC Accord", "Category": "OPEC Policy", "Brief Market Context": "First coordinated production cuts since 2008 to support crashing prices."},
    {"Date": "2018-05-08", "Event": "US Withdraws from JCPOA", "Category": "Sanctions", "Brief Market Context": "Re-imposed severe sanctions on Iranian crude exports, tightening global supply."},
    {"Date": "2019-09-14", "Event": "Abqaiq Drone Attacks", "Category": "Conflict", "Brief Market Context": "Knocked out 5.7 million barrels per day of Saudi capacity."},
    {"Date": "2020-03-06", "Event": "Saudi-Russia Price War", "Category": "OPEC Policy", "Brief Market Context": "Breakup of initial OPEC+ talks led to competitive price slashing."},
    {"Date": "2020-03-11", "Event": "WHO COVID-19 Declaration", "Category": "Economic", "Brief Market Context": "Global industrial lockdowns led to a dramatic and historic collapse in fuel demand."},
    {"Date": "2020-04-12", "Event": "Historic OPEC+ Output Cut", "Category": "OPEC Policy", "Brief Market Context": "Unprecedented agreement to slash production by 9.7M bpd to stabilize markets."},
    {"Date": "2022-02-24", "Event": "Russian Invasion of Ukraine", "Category": "Conflict", "Brief Market Context": "Mass western sanctions on Russian energy caused extreme prices and reshaped supply lines."}
]

# Create DataFrame
df = pd.DataFrame(events_data)

# Ensure the data directory exists
os.makedirs("data", exist_ok=True)

# Save to CSV
output_path = "data/events.csv"
df.to_csv(output_path, index=False)
print(f"Success! Historical events dataset generated at: {output_path}")
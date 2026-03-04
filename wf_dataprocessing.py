import pandas as pd
from pathlib import Path

IN = Path("data_original/CrashDataReport.csv")
OUT = Path("data_processing/tempe_accidents_processed.csv")


#process data

def process_data():
    #load csv
    data = pd.read_csv(IN)
    #coordinates in tempe
    data = data[(data["Latitude"] >= 33.320) & (data["Latitude"] <= 33.450) & (data["Longitude"] >=-111.975) & (data["Longitude"] <= -111.870)]

    #severe crashes injuries (or anything related) only goes through
    severe_accident = ["Fatal","Suspected Serious Injury", "Incapacitating Injury", "Non Incapacitating Injury"]
    data=data[data["Injuryseverity"].isin(severe_accident)]

    data["DateTime"] = pd.to_datetime(data["DateTime"])
    data["hour_of_day"] = data["DateTime"].dt.hour

    data = data[
        [
            "Latitude", "Longitude", "DateTime","hour_of_day", "Age_Drv1","Unitaction_One","Age_Drv2","Unitaction_Two", "JunctionRelation" , "Lightcondition", "Injuryseverity", "StreetName", "CrossStreet", "Collisionmanner"
        ]
    ]
    #exlcude nulls
    data = data.dropna()

    data.to_csv(OUT, index=False)
    print("Saved Processed Data: ", OUT)

if __name__ == "__main__":
    process_data()
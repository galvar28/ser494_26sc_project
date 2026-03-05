
import pandas as pd
import matplotlib.pyplot as plot
import seaborn as sns
from pathlib import Path

IN = Path("data_processing/tempe_accidents_processed.csv")

OUT_STATS = Path("data_processing/summary.txt")
OUT_CORR = Path("data_processing/correlations.txt")

Visuals = Path("Visuals")

def main():
    data = pd.read_csv(IN)
    if "Age_Drv1" in data.columns:
        data["Age_Drv1"] = pd.to_numeric(data["Age_Drv1"], errors="coerce")
        data = data[data["Age_Drv1"] < 100]

    if "Age_Drv2" in data.columns:
        data["Age_Drv2"] = pd.to_numeric(data["Age_Drv2"], errors="coerce")
        data = data[data["Age_Drv2"] < 100]

    data["DateTime"] = pd.to_datetime(data["DateTime"], errors="coerce", utc = True)
    hour_time_local_time = data["DateTime"] + pd.Timedelta(hours =-7)
    data["hour_of_day"] = hour_time_local_time.dt.hour

    if "Lightcondition" in data.columns:
        light_data = data["Lightcondition"].astype(str).str.strip()
        data["is_night"] = light_data.str.contains("Dark|Dusk|Dawn", case = False, na = False)
    else:
        data["is_night"] = data["hour_of_day"].isin([20,21,22,23,0,1,2,3,4,5])

    data["day_or_night"] = data["is_night"].map({True: " Night", False: " Day"})




    quantitative_columns = ["Latitude", "Longitude", "Age_Drv1", "Age_Drv2", "hour_of_day"]

    summary = data[quantitative_columns].describe()
    with open(OUT_STATS,"w") as w:
        w.write(str(summary))

    with open(OUT_STATS, "a") as w:
        w.write("\n\nCollisionManner Counts \n")
        w.write(str(data["Collisionmanner"].value_counts()))

    corr = data[quantitative_columns].corr()
    with open(OUT_CORR,"w") as w:
        w.write(str(corr))


    if "Lightcondition" in data.columns:
        lightCondition_clean = data["Lightcondition"].astype(str).str.strip()
        lightCondition_clean = lightCondition_clean.replace({
            "Dark Lighted": "Dark",
            "Dark Not Lighted": "Dark",
            "Dark Unknown Lighting": "Dark",
            "Dusk": "Low Light",
            "Dawn": "Low Light",
            "51": "Unknown",
            "Unknown 51" : "Unknown"
        })
        data["Lightcondition_clean"] = lightCondition_clean
        plot.figure()
        (data["Lightcondition_clean"].value_counts().plot(kind="bar"))
        plot.title("Severe Crashes by Lighting Condition in Tempe")
        plot.xlabel("Lighting Condition")
        plot.ylabel("Number of Severe Crashes")
        plot.tight_layout()
        plot.savefig(Visuals/"lightingConditions.png")
        plot.close()





    day_crashes = data[(data["hour_of_day"] >=6) & (data["hour_of_day"] < 18)]
    night_crashes = data[(data["hour_of_day"] <6) | (data["hour_of_day"] >= 18)]
    plot.figure()
    plot.scatter(day_crashes["Longitude"], day_crashes["Latitude"], color = "orange", alpha = 0.5, s = 12, label = "Daytime")
    plot.scatter(night_crashes["Longitude"], night_crashes["Latitude"], color = "darkblue", alpha = 0.6, s = 12, label = "Nighttime")
    plot.title("Spatial Distribution of Severe Crashes in Tempe")
    plot.xlabel("Longitude")
    plot.ylabel("Latitude")
    plot.legend()
    plot.tight_layout()
    plot.savefig(Visuals/"Spatial_Distribution_crash_locations.png")
    plot.close()




    plot.figure()
    sns.kdeplot(x=day_crashes["Longitude"], y=day_crashes["Latitude"], fill = True, levels=30)
    #sns.kdeplot(x=night_crashes["Longitude"], y=night_crashes["Latitude"], fill=True, levels=30, cmap="Reds", alpha=.5)
    plot.title("Crash Density HeatMap of Severe Crashes in Tempe (in Day)")
    plot.xlabel("Longitude")
    plot.ylabel("Latitude")

    plot.tight_layout()
    plot.savefig(Visuals / "Crash_Density_HeatMap_of_Tempe_inDay.png")
    plot.close()

    plot.figure()
    #sns.kdeplot(x=day_crashes["Longitude"], y=day_crashes["Latitude"], fill=True, levels=30)
    sns.kdeplot(x=night_crashes["Longitude"], y=night_crashes["Latitude"], fill=True, levels=30)
    plot.title("Crash Density HeatMap of Severe Crashes in Tempe (in Night)")
    plot.xlabel("Longitude")
    plot.ylabel("Latitude")

    plot.tight_layout()
    plot.savefig(Visuals / "Crash_Density_HeatMap_of_Tempe_inNight.png")
    plot.close()



    plot.figure()
    data.groupby("hour_of_day").size().sort_index().plot(kind = "bar")
    plot.title("Severe Crashes by Hour of Day (Tempe Local Time)")
    plot.xlabel("Hour of Day")
    plot.ylabel("Number of Severe Crashes")
    plot.tight_layout()
    plot.savefig(Visuals / "crashesByHour.png")
    plot.close()



    driver_action_data = pd.concat([data["Unitaction_One"], data["Unitaction_Two"]]).astype(str).str.strip()
    driver_action_count = driver_action_data.value_counts().head(5)
    plot.figure()
    driver_action_count.plot(kind="pie", autopct="%1.1f%%", startangle = 90)
    plot.title("Driver Actions in Severe Crashes in Tempe (Both Vehicles)")
    plot.ylabel("")
    plot.tight_layout()
    plot.savefig(Visuals / "driver_actions_piechart.png")
    plot.close()



    junction_data = night_crashes["JunctionRelation"]. astype(str).str.strip()
    junction_counts = junction_data.value_counts()
    top_junction_data = junction_counts.head(5)
    top_junction_data["Other"] = junction_counts.iloc[5:].sum()

    plot.figure()
    top_junction_data.plot(kind="bar")
    plot.title("Severe Crashes by Junction Relation in Tempe at Night")
    plot.xlabel("Roadway Relation")
    plot.ylabel("Number of Severe Crashes")
    plot.tight_layout()
    plot.savefig(Visuals / "nighttime_junction_relation_crashes.png")


    intersections =  night_crashes["CrossStreet"].astype(str).str.strip()
    intersections = intersections.value_counts().head(25)
    plot.figure()
    intersections.plot(kind="bar")
    plot.title("Severe Crashes by Intersection in Tempe (NightTime)")
    plot.xlabel("Intersection")
    plot.ylabel("Number of Severe Crashes")
    plot.tight_layout()
    plot.savefig(Visuals / "intersection_crashes.png")
    plot.close()



    night_streets =  night_crashes["StreetName"].astype(str).str.strip()
    night_streets = night_streets.value_counts().head(20)
    plot.figure()
    night_streets.plot(kind="bar")
    plot.title("Night Time Severe Crashes by Street in Tempe")
    plot.xlabel("Street Name")
    plot.ylabel("Number of Severe Crashes")
    plot.tight_layout()
    plot.savefig(Visuals / "street_crashes_by_street.png")
    plot.close()






    night_data = data[data["is_night"] == True]
    collision_manner = night_data["Collisionmanner"].astype(str).str.strip()
    night_data["Collisionmanner_clean"] = collision_manner
    top_collision = collision_manner.value_counts().head(6).index
    filtered = night_data[night_data["Collisionmanner_clean"].isin(top_collision)]


    collision_data = pd.crosstab(filtered["hour_of_day"],filtered["Collisionmanner_clean"])
    collision_data = collision_data.reindex(range(24), fill_value=0)

    collision_data.plot(kind="bar")
    plot.title("Severe Crashes by Collision Manner and Hour in Tempe")
    plot.xlabel("Hour of Day")
    plot.ylabel("Number of Severe Crashes")
    plot.tight_layout()

    plot.savefig(Visuals / "collision_manner_crashes_after_sunset.png")
    plot.close()





    night_data = data[data["is_night"] == True]
    driver_action_data = pd.concat([night_data["Unitaction_One"], night_data["Unitaction_Two"]]).astype(str).str.strip()
    driver_action_count = driver_action_data.value_counts().head(5)
    plot.figure()
    driver_action_count.plot(kind="pie", autopct= "%1.1f%%", startangle = 90)
    plot.title("Driver Actions in Nighttime Severe Crashes in Tempe")
    plot.ylabel("")
    plot.tight_layout()

    plot.savefig( Visuals / "nighttime_driver_ severe_actions_piechart.png")
    plot.close()


    collision_hour_pct = (pd.crosstab(data["hour_of_day"], data["Collisionmanner"], normalize="index") * 100)

    plot.figure()
    collision_hour_pct.plot(kind="line")
    plot.title("CollisionManner Distribution in Tempe by Hour of Day (%)")
    plot.xlabel("Hour of Day")
    plot.ylabel("Percent of Severe Crashes ")
    plot.legend(title = "CollisionManner", bbox_to_anchor=(1.05,1), loc = "upper left")
    plot.tight_layout()
    plot.savefig(Visuals / "collision_manner_by_percent_hour.png", bbox_inches="tight")
    plot.close()

    coliision_by_day_night = (data.groupby(["Collisionmanner", "day_or_night"]).size())
    plot.figure()
    coliision_by_day_night.plot(kind="bar")
    plot.title("Collision Manner by Day vs Night")
    plot.xlabel("Collision Manner")
    plot.ylabel("# of Severe Crashes")
    plot.tight_layout()

    plot.savefig(Visuals / "collision_manner_by_night_and_day.png")
    plot.close()

if __name__ == "__main__":
    main()
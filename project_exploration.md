#### SERX94: Exploratory Data Munging and Visualization
####  After Sunset Severe Crash Risk Analysis in Phoenix and Tempe: Time of Day and Street Pattern Findings
####  Gabriel Alvarez
####  2/28/26

## Basic Questions
**Dataset Author(s):** Arizona Department of Transportation

**Dataset Construction Date:** June 11, 2018    Updated August 27, 2025 

**Dataset Record Count:** 56,707

**Dataset Field Meanings:** 

**Latitude:** Geographic latitude coordinate of the crash location in degrees

**Longitude**Geographic longitude coordinate of the crash location in degrees


**DateTime** TimeStamp when crash occurred in Arizona local time

**hour_of_day** the hour of the day that the crash took place

**Age_Drv1** age of the primary driver involved in the crash

**Age_Drv2** age of the second driver (if present)

**Junction_Relation** Describes the roadway context of the crash location

**Lightcondition** Describes if the accident took place during daylight, dusk, dawn or dark

**Injuryseverity**: Describes the injury severity of drivers 1 and/or 2

**StreetName** The StreetName where the accident took place in Tempe

**CrossStreet** The CrossStreet where the accident took place in Tempe

**Collisionmanner** The type of collision the accident 

**Dataset File Hash(es):** aefd255c333b450fcb7b667d3bbaf051

## Interpretable Records
### Record 1
**Raw Data:** 33.42191,-111.95221,2012-01-01 07:25:00+00:00,7,23.0,Making Left Turn,20.0,Going Straight Ahead,Intersection Non Interchange,Dark Lighted,Non Incapacitating Injury,University Dr,Hardy Dr,ANGLE (Front To Side)(Other Than Left Turn)


**Interpretation:** The crash (Located at 33.42191 Latitude and -111.95221) at January 1st 2012 at 7:25 am (hour 7 of the day)
occurred on University Drive and Hardy DR at an intersection non interchange. Driver 1 (Age 23) was making a left turn at the intersection while driver 2(Age 20) was going straight ahead.
Driver 1 Hit Driver 2 at an angle (front to side). It was dark but streetlights were on and the drivers involved suffered non-incapacitating injuries. 

### Record 2
**Raw Data:** 33.35406,-111.89384,2012-01-09 16:52:00+00:00,16,63.0,Going Straight Ahead,39.0,Making Right Turn,Intersection Related Interchange,Daylight,Fatal,Price Rd,Curry St,Rear End


**Interpretation:** The crash (Located at 33.35406 Latitude and -111.89384) at January 9th 2012 at 4:52 pm (hour 16 of the day)
occurred on Price Road and Curry Street at an intersection related interchange. Driver 1 (Age 63) was going straight ahead while driver 2 (Age 39) was making a right turn.
The driver behavior may indicate sudden braking or following too closely in front of him/her taking a right turn and resulted in a rear end collision. It was daytime and the drivers involved suffered fatal injuries, meaning the accident had significant force. 


## Background Domain Knowledge

Traffic Accidents is a deep public safety concern all around the world, and in this context, in Tempe Arizona.
Crashes are an unfortunate part of driving, that is why it is critical drivers must be sober, and attentive on the road, as wrecks can lead to severe injury and in worst cases fatal.
In this project it aimed to understand when and where severe crashes occur. It's important to pinpoint these roads and intersections so that the city can address a solution to reduce the number of accidents, as their goal is 0 accidents.
By studying this dataset, Tempe can identify patterns and trends that can help explain why crashes happen and any related conditions of the weather and or street may contribute to these factors.

This study aimed to prove that the roadway design is a crash risk. As indicated in the dataset most accidents happen in intersections, for a variety of reasons that ultimately come down to driver judgement. A driver who commits an error such as failing to yield/stop/turn, is at risk for an intersection crash, which include angle collisions, read end collisions,
and turning onto traffic. According to the Federal Highway Administration, "Transportation agencies often analyze intersection crash patterns to determine whether roadway design or traffic control systems."
This quote is the objective of this project, but it takes it a step further and uses a variety of quantitative and quality data as described above. 

This project also aimed to take into account an important factor affecting crash risk is the time of day along with the lighting conditions. Nigh time driving
increases risk of crash as visibility is reduced and drivers may have a delayed reaction time seeing other vehicles, hazards etc.
Even when although streetlights can aid visibility , darkness still plays a role for drivers to make quick decisions that wouldn't pose a problem if it was daytime. 
The National Highway Traffic Safety Administration demonstrates that " studies have shown that crashes occurring at night often have higher injury severity  compared to crashes during daylight."

The City of Tempe collects detailed crash data to better understand trends and patterns of driver crashes. By deeply analyzing crash location, time of day, characteristics of the road, and driver actions,
The City can identify high risk areas and work to improve road safety though actions such as better traffic control, road design, speed bumps, adding more speed cameras and punishing speeders with heavy fines.

Sources: 
https://highways.dot.gov/safety/intersection-safety/about
https://performance.tempe.gov/datasets/tempegov::1-08-crash-data-report-detail/about
https://www.nhtsa.gov/research

## Dataset Generality
The selected dataset in this project represents real world traffic crashes reported in the city of Tempe. The data came from official crash reports that have been collected by Tempe's city government. Since the records in the csv file are based on actual 
accidents in Tempe, it reflects real life driving conditions, roadway environments and driver behavior within the Phoenix metropolitan area.
This Dataset contains thousands of crash records collected over the last ~15 years. This large number of observations ensures that the distribution of crashes reflects typical traffic patterns rather than isolated events. 
For example, the dataset includes common crash types such as rear-end collisions, intersection crashes and crashes involving turning vehicles. 
Although the scope of the project focuses on crashes in Tempe, many patterns observed in this dataset are similar to other cities. This especially includes high traffic intersections, roads, traffic flow, time of day and road conditions.
In all, this dataset provides a look into how severe crashes occur in cities such as Tempe.
## Data Transformations
### Transformation 1
**Description:** Dataset was filtered to include only crashes that resulted in fatal or severe  injuries. All other injuries were removed so that the focus was on fatal and severe accidents

**Soundness Justification:** In my Project Proposal, I outlined the goal to analyze patterns in severe traffic crashes. Filtering the dataset ensured it included only serious, fatal and severe injuries. It narrowed the dataset to the relevant crash types of the study

### Transformation 2
**Description:** Age of Drivers 1 and 2 were converted to int values using pandas. Values that were unreasonable such as age >100 or ages that couldn't be converted were coerced to missing values were filtered out. 

**Soundness Justification:** Driver Age must be numeric in order to calculate the statistics such as averages and correlations. Removing unrealistic age values prevents entry errors from influencing the analysis of the project. 

### Transformation 3
**Description:** The DateTime format was converted into a datetime format using pandas, a new variable (called hour_of_day) was created by extracting the hour value from the crash time

**Soundness Justification:** Extracting the hour led to creating my visual (crashesByHour) to capture the amount of crashes that occurred during the day. This transformation created a useful feature for analyzing time of day crash patterns.



### Transformation 4
**Description:** day_or_night variable was created to classify accidents that took place either day or night.It took in the hour_of_day variable and checked if the hours were during the day, or nighttime. Also Lighting conditions.

**Soundness Justification:** Grouping Day and Night Crashes led to a few visuals I created to analyze trends and patterns on how lighting conditions affected crash risk. 



## Visualizations
### Visual 1 ![collision_manner_crashes_after_sunset.png](visuals/collision_manner_crashes_after_sunset.png)
**Analysis:** This visual analyzed the relationship of the types of collision manner crashes when it was dark. This included 
hours after dusk and before dawn. Most Collisions happened between hour 17 (5pm) amd 21(9pm). Left turn crashes and rear end crashes were more frequent during these hours
This shows that intersections and turning within an intersection contributed to nighttime crashes.

### Visual 2![collision_manner_crashes_by_hour_of_day.png](visuals/collision_manner_crashes_by_hour_of_day.png)
**Analysis:** This visual analyzed the relationship of the types of collision manner crashes across the whole day. The number of crashes
is common during typical commuting times (7am-9am and 2pm to 6pm). Angle crashes, left turn crashes and rear end crashes were more frequent during these hours
This shows that higher traffic volume increases driver interactions that contributed to each accident

### Visual 3![Crash_Density_HeatMap_of_Tempe_inDay.png](visuals/Crash_Density_HeatMap_of_Tempe_inDay.png)
**Analysis:** This visual shows the spatial density of severe Crashes in Tempe during the daytime hours. Darker shaded areas represent
locations where crashes occur more frequently, and lightly shaded areas occur less frequently. This clustering suggests that severe crashes are concentrated around 
33.42 Latitude -111.93 Longitude, which is near S Mcallister Ave, E University Dr and S Rural Rd

### Visual 4![Crash_Density_HeatMap_of_Tempe_inNight.png](visuals/Crash_Density_HeatMap_of_Tempe_inNight.png)
**Analysis:** **Analysis:** This visual shows the spatial density of severe Crashes in Tempe during the nighttime hours. Darker shaded areas represent
locations where crashes occur more frequently, and lightly shaded areas occur less frequently. This clustering suggests that severe crashes are concentrated around 
33.423 Latitude -111.92 Longitude, which is near S McClintock Dr, E University Dr and S Rural Rd and E Rio Salado Parkway


### Visual 5![crashesByHour.png](visuals/crashesByHour.png)
**Analysis:** This visual shows the number of severe crashes throughout hours of the day. According to the visual, Crashes 
are more frequent during the morning rush (7-8am) and the number of accidents increases every hour after 9am until 5pm where it climaxes. After 5 the count decreases.
The pattern suggests higher traffic volume and rush hours contributes to more cars on the road leading to more driver interactions that may lead to accidents.

### Visual 6![driver_actions_piechart.png](visuals/driver_actions_piechart.png)
**Analysis:** This Pie chart shows the percentages of the types of driver actions that led to an accident. More than half were going straight ahead
with making a left turn about 1/5 of the count, ~10 % were stopped in trafficway while the other 10 % was making a right turn and crossing road.
The pattern suggests that majority crashes happen during normal driving movement (suggesting driver was not paying attention to the road) and turning at intersections
where drivers interact with cross traffic.

### Visual 7![intersection_crashes.png](visuals/intersection_crashes.png)
**Analysis:** This visual Analyzed the amount of severe crashes in Tempe's intersections. The Visual shows that 
Rural Rd, Hardy Dr and Priest Dr have the highest counts as accidents. This suggests that these roads in the nighttime and its intersections
experience more accidents, possibly due to higher traffic volume and or complex intersection layouts

### Visual 8![lightingConditions.png](visuals/lightingConditions.png)
**Analysis:** This visual shows the Severe crashes by lighting conditions in Tempe. There are more accidents in the daylight
then dark and low light times. This is of course due to traffic volume and more people on the roads during the day then at night.


### Visual 9![nighttime_junction_relation_crashes.png](visuals/nighttime_junction_relation_crashes.png)
**Analysis:** This visual represents the amount of crashes by roadway relation. The highest number of crashes occur in areas not related to a junction
and at intersections not part of an interchange. This visual shows that at night severe crashes happen on regular road segments and normal intersections.


### Visual 10![Spatial_Distribution_crash_locations.png](visuals/Spatial_Distribution_crash_locations.png)
**Analysis:** This visual shows the spatial distribution of crashes in Tempe separated by color of night and day. It uses Longitude and Latitude to pinpoint the accident
. The crashes appear clustered around high volume streets and intersections. Both daytime and nighttime crashes follow an almost similar spatial pattern, showing that the streets no matter what time 
experience higher crashes. 

### Visual 11![street_crashes_by_street.png](visuals/street_crashes_by_street.png)
**Analysis:** This Visual analyzes the nighttime accidents by streets. University Dr, Baseline Rd, Broadway Rd show the highest counts 
of accidents during the night. This suggests the roads are more frequently used and with more traffic comes more driver interactions that lead to accidents.

### Visual 12!![collision_manner_by_night_and_day.png](visuals/collision_manner_by_night_and_day.png)
**Analysis:**
This visualization compares the amount of severe crashes by collision type during day and night. A trend that is noticed 
is that left turn and rear ended collision appear most often in both night and day. This shows that lighting doesn't play a factor regardless of 
driving conflicts, especially intersections. 
### Visual 13![collision_manner_by_percent_hour.png](visuals/collision_manner_by_percent_hour.png)
**Analysis:** This visualization shows how the percentage of different collision types changes throughout the day. As seen in last visual
Angle crashes and left turn crashes make up a significant portion of severe crashes. This shows us that turning movements and intersection conflicts are the most frequent cause of severe crashes
#### SERX94: Project Proposal
#### (title): After Sunset Severe Crash Risk Analysis in Tempe, Arizona: Using Roadway Context, Lighting Conditions and Time of Day Patterns
#### Anonymous
#### (date) 3/23

Keywords:
severe crashes, street design, collision manner, time of day patterns, spatial clustering

Description:
This project analyzes severe crashes in Tempe Arizona to better understand how crash type changes across roadway context
, lighting condition and the time of day. The main goal is to identify patterns in severe crashes and then build a ML model to predict 
the collision manner category of severe crashes across different roadway contexts in Tempe. The dataset utilized comes from 
the city of Tempe 1.08 Crash Data Report and covers dates January 1 2012 to June 19 2025. The processed dataset under data_processing
 includes fields such as : latitude, longitude, time, driver age, junction relation, lighting condition, street name, cross street, injury
severity and collision manner.

For the ML part: the Target will use a simplified version of collision manner with 4 main groups: left turn, rear end, angle and other.
This will keep the project scope not too big nor small 

Intellectual Merit:
This project has deep value as it looks beyond the just counting crashes. It deeply analyzes where severe crash types in Tempe change based on roadway context 
, lighting condition and hour of day. This project can give insight to Tempe officials to show which certain roads, intersections or time are more associated 
with angle, left turn , or rear end crashes. This further demonstrate safety insights in Tempe as it turns a raw crash record into clear patterns using visual analysis
and ML. 


Data Sourcing:
As I have stated the main data set is the City of Tempe 1.08 Crash Data Report(detail) that covers 1/1/12 to 6/19/25
Link(https://performance.tempe.gov/datasets/tempegov::1-08-crash-data-report-detail/about)
fields are states in project exploration.md and the dataset was cleaned and filtered to focus on severe crashes in Tempe

Background Knowledge:
1. https://www.phoenix.gov/administration/departments/streets/safety-improvements.html

2. https://highways.dot.gov/

3. https://doi.org/10.1038/s41598-022-25361-5


Related Work:

1. https://doi.org/10.1016/j.jsr.2019.04.007

2. https://doi.org/10.1080/15389588.2023.2234530

3. https://doi.org/10.1038/s41598-022-25361-5
4. https://www.iihs.org/research-areas/fatality-statistics/detail/yearly-snapshot
5. https://vegasvalleylaw.com/blog/car-crash-statistics/
6. https://www.ddlawtampa.com/resources/car-accident-statistics/

Research Objectives:

RO1: explore severe crash patterns in Tempe using charts and maps

RO2: Build a ML model to predict simplified collision (as stated earlier) manner categories



RO3: Evaluate results from RO1 by measuring how well it predicts collision manner categories

RO4: Use results of the model to identify practical safety insights for severe crashes on different roads and intersections
in City of Tempe. 




PreRegistration:

Model will output collision manner category with Left turn, rear end angle and other. 
It will input: Junction Relation, Lightcondition and hour_of_day
also worth mentioning (if time permits) street name, unitaction one and two, age of driver 1 and 2

Important Features:
1) JunctionRelation
2) Lightcondition
3) hour_of_day
These fields are interpretable and closely related to crash type

Hypothesis for all 3 selected inputs:

 Junction Relation: Will likely affect collision manner as intersections and similar roadway features are expected to have 
more left turn and angle crashes more then other roadway settings

Light Condition: will affect collision manner as reduced visibility could change the pattern of severe crash types compared 
when its day. But the amount of drivers could swing it the opposite way.

hour_of_day: Will affect collision manner as crash type could vary during differnt traffic cycles like 9am rush, 5pm rush and latenight periods.

Hypothesis for feature pairs
1. JunctionRelation and  Lightcondition:  the effect of roadway context on crash type may change depending on visibility

2. JunctionRelation  and hour_of_day: the effect of roadway context on crash type may change depending on time of day

3.  Lightcondition and hour_of_day: both of these feautures together can suggest differences in severe crash types


Quick Note: this revised proposal narrows the scope to Tempe only, simplified collision manner prediction and focused feature
set using roadway layout/condition, day vs night (lighting condition ) and hour of day. 
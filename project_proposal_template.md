#### SERX94: Project Proposal
#### (title): After Sunset Severe Crash Risk Analysis in Phoenix and Tempe: Time of Day and Street Pattern Findings
#### Anonymous
#### (date) 1/28

Keywords:
severe crashes, street design, Phoenix Metro, time of day patterns, spatial clustering

Description:
This project will focus on the relationship of severe crashes in the Phoenix metropolitan area based on the time off day and street patterns.

Intellectual Merit:
It can lead to insight on identifying where accidents are more prone based on time of day and street design data in the Phoenix area. This can inform the target audience (ADOT) to provide understanding to prevent injuries, deaths, and reduce property damage. Most crash summaries only outline location and time of incident. This project will take it a step further and analyze street patterns (intersection, local street, freeways, 4 corner stops, etc.) after sunset. This approach will help identify trends of what street pattern is most at risk. Time will be a critical factor as we must analyze the time of the crash of an incident, what day of the week it took place and if it was late afternoon, late night and early morning. I am also restricting this project to severe crashes and excluding minor crashes so that the data can give us a more meaningful insight on conditions associated with severe injuries. Comparing cities in the Phoenix metropolitan area will also give us insight if patterns are inconsistent or not across different areas and if socioeconomic factors play a huge role in finding the risk analysis of severe crashes. Overall, the intellectual value is to translate messy data into interpretable findings using applied data science methods.

Data Sourcing:
I will collect data from a variety of sources. The primary data I need is crash data in the Phoenix metropolitan area. This comes from the geographic information system (GSI) of Maricopa County. Data from this website can be retrieved and downloaded. The fields needed will include crash location (coordinates?), timestamp, crashtype and roadway design. This data will serve as useful as it is quantitative, and will help lead to discoveries of when and where are the most likely severe crashes. Next I will need to pull street design features, and data I need to access will be on OpenStreetMap. To retrieve their website contains an overpass API, but also offers to download(export) the data. This will further show the relationship between street patterns and severe crashes. I will also pull socioeconomic data from the US Census to show the correlation between different neighborhoods and crashes. Finally we will create a final analysis dataset with each row containing severity, what city is the crash, timestamp, street context features and socioeconomic attributes.

Background Knowledge:
1. https://www.phoenix.gov/administration/departments/streets/safety-improvements.html

2. https://highways.dot.gov/

3. https://doi.org/10.1038/s41598-022-25361-5

Related Work:

1. https://doi.org/10.1016/j.jsr.2019.04.007

2. https://doi.org/10.1080/15389588.2023.2234530
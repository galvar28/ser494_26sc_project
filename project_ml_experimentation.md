#### SERX94: Experimentation
####  (Experimentation)
####  (Anonymous)
####  (4/20/26)


## Explainable Records
### Record 1
**Raw Data:** junction_relation_cleaned = intersection_non_interchange, light_condition_cleaned = daylight, hour_of_day = 16,
predicted collision_manner_cleaned = left_turn          actual label left_turn

Prediction Explanation:**
This record strongly suggests that the model works as intended. once again junction relation is the key factor in determining output
as in a intersection non interchange, iit creates traffic movement where left turn crashes are common, as vehicles cross paths
wait for openings and must interact with incoming traffic, which doesn't happen in other simpler road contexts. This comes 
to show that the roadway context in this case supports the left turn prediction. light condition helps the output make sense as
visibility is better the crash pattern more reflects traffic during the hour_of_day which is 16 (4pm). With these inputs
the model was correct and makes this prediction easy to defend  while also mathcing the revised project proposal that Junction
Relation would be the strongest predictors as they present different rates of driver interaction and crossing paths. This 
is a clear example that the model successsuly uses interpretable roadway context to produce a prediction that makes sense 
statistically and logically.


### Record 2
**Raw Data:** junction_relation_cleaned = not_junction_related, light_condition_cleaned = daylight, hour_of_day = 16,
predicted collision_manner_cleaned = rear end           actual label: angle

This record shows a case where the prediction made sense but wasn't necessarily true. What decided this output was the 
roadway context. not_junction_related suggests that vehichles are more likely to travel in a same common direction rather 
than crossing paths, like in a normal intersection. Which could make sense as to why it predicted rear_end. It was evidence
that rear end collision happen more commonly in not junction related roadway settings. Daylight matters as well as visibility 
doesn't play a huge factor and the model doesn't place as much importance as roadway context. Hour  16 (4pm about) also 
suggests that since its late afternoon, more people are on the road (see visualization) and as a result there are more chances 
for accidents. More people more chances to get into collisions. This shows a good example of the model making a reasonable 
output but not quite correct.

Prediction Explanation:** 
## Interesting Features
### Feature A
**Feature:** Junction Relation

**Justification:** I chose JunctionRelation as it is the clearest and most common sense feature to explain how a crash could 
happen given the kind of roadway context it was set in. It's important as intersections, driveways, walkways and non junction
roads create different kinds of vehicle movement and collision manner depends how vehicles interact

### Feature B
**Feature:** Lightcondition

**Justification:** I chose Lightcondition as visibility can play a role in determining the type of crash the model expects.
Even it roadway context is the same . But light can play a role as crashes in daylight or nightime might not follow the same 
pattern as their coutnerparts. This feautre helps show whether the model changes the prediction when the driving environment 
is not  a main factor and other features can reveal more insight.


### Feature C
**Feature:**hour_of_day

**Justification:** I chose hour_of_day as road conditions and traffic behavior are constantly changing throughout the day.
The same roadway/intersection has different behavior at different times of the day and its important to include in this model 
as it helps reveal whether the model is reacting to time based traffic context or refers to the other features for the output.

## Experiments 
### Varying A
**Prediction Trend Seen:** When Junction relation was changed and the other 2 features hour_of_day and lightcondition were fixed,
the model when junctionrelation = intersection_non_interchange, intersection_4_way_202 and intersection_interchange
were predicted as left turn, while not junction related was predicted as rear end and driveway was predicted as angle.
This variety of results show that this feature had a strong effect on the model. Prediction varied and the output was determined
based on this feature.

### Varying B
**Prediction Trend Seen:** When LightCondition was altered and hour_of_day and junction relation was fixed, model predicted rear end
in daylight but it was then changed to other in all non daylight conditions. Which demonstrates that this feature did have 
some factor into the output but not as much as feature A. 

### Varying C
**Prediction Trend Seen:** When hour of day was changed and junctionrelation and lightcondition stayed the same the model
 stayed at rear end for every hour. It suggests that hour of day had little effect in this case. So we can see that Feature A
was the main factor for driving the output.
### Varying A and B together
**Prediction Trend Seen:** When JunctionRelation and LightCondition were changed but hour of day fixed, it still showed 
that JunctionRelation was the main drive of the output but however there were a few cases that lightcondition factored in the 
output. For example intersection_non_interchange stayed left turn accross all light conditions and intersection_related_206
stayed other and driveway stayed at angle. However intersection related interchange changed from rear end in daylight and darklighted
to angle in dusk_dawn, dark_not_lighted and other. Not junction related also changed from rear end in daylight to other in darker 
or less standard conditions. This comes to show that Feautre A carries the decision, but in some cases feautre B can alter the output
when combined.



### Varying B and C together
**Prediction Trend Seen:** When LightCondition and hour_of_day were altered while JunctionRelation was fixed at not_junction_related,
 lightcondition mattered more. In daylight predictioon stayed at rear end for all hours but in dark lighted, dusk_dawn, 
dark not lighted and other model predicted rear end only at hours 0 and 1, but changed for the rest of the day which is quite
interesting. Like stated hour of day did have a effect on the prediction but only within some lighting conditions.



### Varying A and C together
**Prediction Trend Seen:** When JunctionRelation and hour of day was changed together with the lightCondition fixed at daylight,
my further claim of JunctionRelation being the heaviest worker is even backed up further. Some roadway settings stayed the 
same accross all hours like intersection_related_non_interchange stayed rear_end, intersection_non_interchange stayed at 
left_turn, intersection_related_206 stayed other and not junction_related stayted at rear end. Some settings did change as
it was later in the day like intersection_related_interchange changed from rear_end to angle at hour 22 and 23 (10 and 11 pm )
and intersection_4_way_202 changed from left_turn to angle starting at hour 17 (5 pm). Driveway stayted the same at angle for most hours
but at hour 23 (11 pm) it switched to left_turn. It suggests that time matters but only after roadway setting has narrowed to 
a likely crash type candidate.

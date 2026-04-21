#### SERX94: Machine Learning Evaluation
#### (Evaluation)
#### (anonymous)
#### (4/19)

## Evaluation Metrics
### Metric 1
**Name:** Accuracy

**Choice Justification:** I chose accuracy since this project has multiclass classification problem where the objective
is to see how often the model predicts the correct collision manner category overall. Accuracy is a standard metric
to evaluate classifiers and fit right into this project.

**Interpretation:** Accuracy was the % of test sames that the model correctly predicted. As you can see in the summary.txt 
in evaluation folder, the baseline accuracy (using Most common class in training data was 30.21 %) where the best decision
tree reached 48.44 %. The trained model showed a improvement by approximately 18% and shows that training a model was better
and more accurate then predicting most common class everytime

### Metric 2
**Name:** Precision, Recall and Fscore by class 

**Choice Justification:** I used Precision, Recall and Fscore by class as accuracy doesn't paint the full picture. It doesn't
show how well the model performs on each crash type. These metrics show more insignt on the model where it lacks and does well

**Interpretation:** These metrics aid in showing that the model performed much better on rear_end, left_turn than on angle
and other. rear_end has a recall of .75 and left_turn had a recall of .65 while angle was at .19 and other was .25, significantly
smaller. So even though the accuracy improved the model still strugled in these sections.

## Alternative Models
### Alternative 0
**Construction:** Decision Tree model version0 max_depth =3 min_samples_leaf = 1. Simple alternative

**Evaluation:** Reached 45.21% accuracy, which shows it did better then baseline but not as well as the best model


### Alternative 1
**Construction:** Decision Tree model version1 max_depth = 7 min_samples_leaf = 6. This lets tree get deeper, while still
managing the size of the leaf groups.

**Evaluation:** 48.13% accuracy which shows it was very close the the main model. Also performed better then alt 0 and baseline model


### Alternative 2
**Construction:** Decision Tree model version2 max_depth = 10 and min_samples_leaf = 10. Deeper tree with more samples in each leaf


**Evaluation:** Model reached a 46.77% accuracy which beat baseline but doesnt pass Alt 1 or the main model.




## Visualization
### Visual 1![img.png](img.png)
**Analysis:** This visual shows the classification report that gives more insight of the model performance. As explained earlier
we can clearly distinct which areas did better in the model then others. rear_end and left_turn F-scores of .59 and .58 
which were the strongest classes compared to angle and other which had f-scores of .25 and .33. This shows a difficult distinction
between identifying crash types correctly. This shows that the selected features chosen in the project revised proposal
were useful for predicting collision types more than others, and the model clearly shows and improvement over the baseline 
but the performance was uneven across the 4 classes.

### Visual 1!![img_1.png](img_1.png)
**Analysis:** The Confusion Matrix demonstrates exactly where the model made errors. It shows that angle crashes were
predicted as left_turn or rear_end and other true crashes were predicted as rear_end. The model likely confused classes 
that share similar roadway context,lighting, and time of day patterns. The confusion matrix supports stronger performance
for rear_end and left_turn as these classes had more correct predictions. While the Matrix demonstrates it learned useful
patterns, it still struggled to clearly seperate all 4 collision manner categories using only the 3 selected features

note- I used UNITACTION1 and UNITACTION2 to experiment, and brought accuracy to 73 and suggested stronger results then those 
highlighted above, but had to comment out, as it didn't align with the proposal revised.

## Best Model

**Model:** Main Model was the best as it had a highest test accuracy % at 48.44 which shows a clear increase in the baseline %
and clearly shows the better option then the alternatives.
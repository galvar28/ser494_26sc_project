from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.model_selection import train_test_split
import pandas as pd

from wf_ml_training import training_decision_tree, save_to_model_file,training_decision_tree_version0,training_decision_tree_version1,training_decision_tree_version2
from wf_ml_prediction import predict_model


def rewording_str_in_csv(cell_value):
    cell_value = str(cell_value).strip().lower()

    if "angle" in cell_value:
        return "angle"
    elif "left turn" in cell_value:
        return "left_turn"
    elif "rear end" in cell_value:
        return "rear_end"
    else:
        return "other"

def rewording_junctionrelation_in_csv(cell_value):
    cell_value = str(cell_value).strip().lower()
    if cell_value == "intersection related non interchange":
        return "intersection_related_non_interchange"

    elif cell_value =="intersection related interchange":
        return "intersection_related_interchange"

    elif cell_value =="intersection non interchange":
        return "intersection_non_interchange"

    elif cell_value =="intersection related 206":
        return "intersection_related_206"

    elif cell_value =="intersection 4 way 202":
        return "intersection_4_way_202"

    elif cell_value =="intersection interchange":
        return "intersection_interchange"

    elif cell_value =="not junction related" :
        return "not_junction_related"

    elif cell_value =="driveway" :
        return "driveway"
    else:
        return "other"


def rewording_LightCondition_in_csv(cell_value):
    cell_value = str(cell_value).strip().lower()
    if "daylight" in cell_value:
        return "daylight"
    elif "dark lighted" in cell_value:
        return "darklighted"
    elif "dusk" in cell_value or "dawn" in cell_value:
        return "dusk_dawn"
    elif "dark not lighted" in cell_value:
        return "dark_not_lighted"
    else:
        return "other"

#def rewording_unitaction_1_in_csv(cell_value):
    cell_value = str(cell_value).strip().lower()

    if "going straight ahead" in cell_value:
        return "going_straight_ahead"
    elif "making left turn" in cell_value:
        return "making_left_turn"
    elif "making right turn" in cell_value:
        return "making_right_turn"
    elif "crossing road" in cell_value:
        return "crossing_road"
    elif "changing lanes" in cell_value:
        return "changing_lanes"
    elif "slowing in trafficway" in cell_value or "stopped in trafficway" in cell_value:
        return "slowing_or_stopped_in_trafficway"
    elif "unknown" in cell_value:
        return "unknown"
    else:
        return "other"

#def rewording_unitaction_2_in_csv(cell_value):
    cell_value = str(cell_value).strip().lower()

    if "going straight ahead" in cell_value:
        return "going_straight_ahead"
    elif "making left turn" in cell_value:
        return "making_left_turn"
    elif "making right turn" in cell_value:
        return "making_right_turn"
    elif "crossing road" in cell_value:
        return "crossing_road"
    elif "changing lanes" in cell_value:
        return "changing_lanes"
    elif "slowing in trafficway" in cell_value or "stopped in trafficway" in cell_value:
        return "slowing_or_stopped_in_trafficway"
    elif "unknown" in cell_value:
        return "unknown"
    else:
        return "other"


#convert text to num columns using dict
def encoding_features_to_dict(X):
    junction_relation_dict = {
    "intersection_related_non_interchange": 0,
    "intersection_related_interchange": 1,
    "intersection_non_interchange":2,
    "intersection_related_206":3,
    "intersection_4_way_202":4,
    "intersection_interchange": 5,
    "not_junction_related":6,
    "driveway":7,
    "other":8
    }


    lightcondition_dict = {
    "daylight":0,
    "darklighted":1,
    "dusk_dawn":2,
    "dark_not_lighted":3,
    "other":4
    }


#    unitaction_dict = {
#  "going_straight_ahead":0,
#    "making_left_turn":1,
#    "making_right_turn":2,
#    "crossing_road":3,
#    "changing_lanes":4,
#    "slowing_or_stopped_in_trafficway":5,
#    "unknown":6,
#    "other":7
#    }


    X = X.copy()
    X["junction_relation_cleaned"] = X["junction_relation_cleaned"].map(junction_relation_dict)
    X["lightcondition_cleaned"] = X["lightcondition_cleaned"].map(lightcondition_dict)
#    X["unitaction1_cleaned"] = X["unitaction1_cleaned"].map(unitaction_dict)
#    X["unitaction2_cleaned"] = X["unitaction2_cleaned"].map(unitaction_dict)

    return X

def evaluate_model(model_name, model, x_test, y_test):
    prediction = predict_model(model, x_test)
    accuracy = accuracy_score(y_test,prediction)

    return {
        "name": model_name,
        "accuracy": accuracy,
        "predictions": prediction
    }

if  __name__ == "__main__":
    # load csv
    df = pd.read_csv("data_processing/tempe_accidents_processed.csv")

    df["collision_manner_cleaned"] = df["Collisionmanner"].apply(rewording_str_in_csv)
    df["junction_relation_cleaned"] = df["JunctionRelation"].apply(rewording_junctionrelation_in_csv)
    df["lightcondition_cleaned"] = df["Lightcondition"].apply(rewording_LightCondition_in_csv)
 #   df["unitaction1_cleaned"] = df["Unitaction_One"].apply(rewording_unitaction_1_in_csv)
 #   df["unitaction2_cleaned"] = df["Unitaction_Two"].apply(rewording_unitaction_2_in_csv)

    new_training_set = df[
        ["junction_relation_cleaned", "lightcondition_cleaned", "hour_of_day", "collision_manner_cleaned"]].copy()

    # create the new csv to keep Junction Relation, lightcondition, hour_of_day
    # and collision_manner_simple

    # remove n/a values in the columns listed above
    new_training_set = new_training_set.dropna()

    # define X and Y
    X = new_training_set[["junction_relation_cleaned", "lightcondition_cleaned", "hour_of_day"]].copy()

    Y = new_training_set["collision_manner_cleaned"]

    # create test and train split

    X_train, X_test, Y_train, Y_test = train_test_split(X, Y, test_size=0.2, random_state=42, stratify=Y)

    # baseline model
    baseline_most_common_class_in_training_data = Y_train.value_counts().idxmax()
    baseline_prediction = [baseline_most_common_class_in_training_data] * len(Y_test)
    baseline_accuracy = accuracy_score(Y_test, baseline_prediction)



    X_train_dict = encoding_features_to_dict(X_train)
    X_test_dict = encoding_features_to_dict(X_test)



#decision tree models
    decision_tree_model_main = training_decision_tree(X_train_dict, Y_train)
    decision_tree_model_version0 = training_decision_tree_version0(X_train_dict, Y_train)
    decision_tree_model_version1 = training_decision_tree_version1(X_train_dict, Y_train)
    decision_tree_model_version2 = training_decision_tree_version2(X_train_dict, Y_train)

#evaluate models

    evaluate_decision_tree_model_main = evaluate_model("Decision Tree main model", decision_tree_model_main, X_test_dict, Y_test)
    evaluate_decision_tree_model_version0 =evaluate_model("Decision Tree main version0", decision_tree_model_version0, X_test_dict, Y_test)
    evaluate_decision_tree_model_version1 =evaluate_model("Decision Tree main version1", decision_tree_model_version1, X_test_dict, Y_test)
    evaluate_decision_tree_model_version2 =evaluate_model("Decision Tree main version2", decision_tree_model_version2, X_test_dict, Y_test)


    combined_results = [evaluate_decision_tree_model_main,evaluate_decision_tree_model_version0,evaluate_decision_tree_model_version1,evaluate_decision_tree_model_version2]

    best_model_result = max(combined_results, key=lambda result: result["accuracy"])


    if best_model_result["name"] == "Decision Tree main model":
        best_model = decision_tree_model_main
    elif best_model_result["name"] == "Decision Tree main version0":
        best_model = decision_tree_model_version0
    elif best_model_result["name"] == "Decision Tree main version1":
        best_model = decision_tree_model_version1
    else:
        best_model = decision_tree_model_version2

    save_to_model_file(best_model)

    output = []
    output.append(f"BASELINE MODEL")
    output.append(f"Most common class in training data: {baseline_most_common_class_in_training_data}")
    output.append(f"BASELINE ACCURACY: {baseline_accuracy * 100}%\n")

    output.append("DECISION TREE MODEL RESULTS")
    for r in combined_results:
        output.append(f"{r['name']} ACCURACY: {r['accuracy'] * 100}%\n")

    output.append(f"Best Model: {best_model_result['name']}")
    output.append(f"Best Model ACCURACY: {best_model_result['accuracy'] * 100}%\n")
    output.append("CLASSIFICATION REPORT FOR BEST MODEL")
    output.append(classification_report(Y_test, best_model_result['predictions'],zero_division=0))
    output.append("\nCONFUSION MATRIX FOR BEST MODEL")
    output.append(str(confusion_matrix(Y_test, best_model_result['predictions'])))

    tree_output = "\n".join(output)
    with open("evaluation/summary.txt","w", encoding = "utf-8") as f:
        f.write(tree_output)

    print(tree_output)


#TEST RUNNING INPUTS IN MODEL

#basically start with sample row copy it but while copying change the feature outlined to something else, call the encode method
#run prediction and print input, pairs and the prediction
    sample_input = X_test.iloc[[0,1]].copy()
    sample_record_dict = encoding_features_to_dict(sample_input)
    sample_prediction = predict_model(best_model, sample_record_dict)
    print("\n\n\n\n\nSample Input RECORD FOR EXPERIMENTATION:")


    for i in range(len(sample_input)):
        print(f"Record {i+1}\n")
        print(sample_input.iloc[i].to_dict())
        print(f"\nPredicted label: {sample_prediction[i]}")
        print(f"\nActual Label: {Y_test.iloc[i]}")


    print("=====================================")

    #define A B C
    A = [
    "intersection_related_non_interchange",
    "intersection_related_interchange",
    "intersection_non_interchange",
    "intersection_related_206",
    "intersection_4_way_202",
    "intersection_interchange",
    "not_junction_related",
    "driveway",
    "other"
    ]


    B = [
    "daylight",
    "darklighted",
    "dusk_dawn",
    "dark_not_lighted",
    "other"
    ]

    C = [0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23]

#A Only Junction Relation
    print("JUNCTION RELATION ONLY")
    records_a = []
    for j in A:
        row = sample_input.iloc[0].copy()
        row["junction_relation_cleaned"] = j
        records_a.append(row)

    records_a = pd.DataFrame(records_a)
    records_a_dict = encoding_features_to_dict(records_a)
    prediction_a = predict_model(best_model, records_a_dict)

    for i in range(len(records_a)):
        print(records_a.iloc[i].to_dict())
        print(f"Predicted Label: {prediction_a[i]}\n\n")


#B Only Light Condition
    print("LIGHT CONDITION ONLY")
    records_b = []
    for l in B:
        row = sample_input.iloc[0].copy()
        row["lightcondition_cleaned"] = l
        records_b.append(row)

    records_b = pd.DataFrame(records_b)
    records_b_dict = encoding_features_to_dict(records_b)
    prediction_b = predict_model(best_model, records_b_dict)

    for i in range(len(records_b)):
        print(records_b.iloc[i].to_dict())
        print(f"Predicted Label: {prediction_b[i]}\n\n")
#C Only Hour of day
    print("HOUR OF DAY ONLY")
    records_c = []
    for h in C:
        row = sample_input.iloc[0].copy()
        row["hour_of_day"] = h
        records_c.append(row)

    records_c = pd.DataFrame(records_c)
    records_c_dict = encoding_features_to_dict(records_c)
    prediction_c = predict_model(best_model, records_c_dict)

    for i in range(len(records_c)):
        print(records_c.iloc[i].to_dict())
        print(f"Predicted Label: {prediction_c[i]}\n\n")

#A and B
    print("JUNCTION RELATION AND LIGHT CONDITION COMBINED")
    records_ab = []
    for j in A:
        for l in B:
            row = sample_input.iloc[0].copy()
            row["junction_relation_cleaned"] = j
            row["lightcondition_cleaned"] = l
            records_ab.append(row)

    records_ab = pd.DataFrame(records_ab)
    records_ab_dict = encoding_features_to_dict(records_ab)
    prediction_ab = predict_model(best_model, records_ab_dict)

    for i in range(len(records_ab)):
        print(records_ab.iloc[i].to_dict())
        print(f"Predicted Label: {prediction_ab[i]}\n\n")

# B and C

    print(" LIGHT CONDITION AND HOUR OF DAY COMBINED")
    records_bc = []
    for l in B:
        for h in C:
            row = sample_input.iloc[0].copy()
            row["lightcondition_cleaned"] = l
            row["hour_of_day"] = h
            records_bc.append(row)

    records_bc = pd.DataFrame(records_bc)
    records_bc_dict = encoding_features_to_dict(records_bc)
    prediction_bc = predict_model(best_model, records_bc_dict)

    for i in range(len(records_bc)):
        print(records_bc.iloc[i].to_dict())
        print(f"Predicted Label: {prediction_bc[i]}\n\n")

#A and C

    print(" LIGHT CONDITION AND HOUR OF DAY COMBINED")
    records_ac = []
    for j in A:
        for h in C:
            row = sample_input.iloc[0].copy()
            row["junction_relation_cleaned"] = j
            row["hour_of_day"] = h
            records_ac.append(row)

    records_ac = pd.DataFrame(records_ac)
    records_ac_dict = encoding_features_to_dict(records_ac)
    prediction_ac = predict_model(best_model, records_ac_dict)

    for i in range(len(records_ac)):
        print(records_ac.iloc[i].to_dict())
        print(f"Predicted Label: {prediction_ac[i]}\n\n")
#wf_ml_training.py
from sklearn.tree import DecisionTreeClassifier
import pickle
#model
def training_decision_tree(X_train,Y_train):
    decision_tree_model = DecisionTreeClassifier(criterion="entropy",random_state=42, max_depth=7, min_samples_leaf=6)
    decision_tree_model.fit(X_train, Y_train)
    return decision_tree_model

def training_decision_tree_version0(X_train,Y_train):
    decision_tree_model = DecisionTreeClassifier(criterion="entropy",random_state=42, max_depth=3, min_samples_leaf=1)
    decision_tree_model.fit(X_train, Y_train)
    return decision_tree_model


def training_decision_tree_version1(X_train,Y_train):
    decision_tree_model = DecisionTreeClassifier(criterion="entropy",random_state=42, max_depth=5, min_samples_leaf=3)
    decision_tree_model.fit(X_train, Y_train)
    return decision_tree_model

def training_decision_tree_version2(X_train,Y_train):
    decision_tree_model = DecisionTreeClassifier(criterion="entropy",random_state=42, max_depth=10, min_samples_leaf=10)
    decision_tree_model.fit(X_train, Y_train)
    return decision_tree_model

#save
def save_to_model_file(model,output_path = "models/decision_tree_model.pkl"):
    with open(output_path,'wb') as f:
        pickle.dump(model,f)
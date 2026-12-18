# Main program for paper "Anomaly Detection in Graphs of Bank Transactions
# for Anti Money Laundering Applications", by B.Dumitrescu, A.Baltoiu, S.Budulan

# Bogdan Dumitrescu 24.01.2022

# Copyright: You can use the programs at will, with no guarantee whatsoever.
# Please cite the paper if you use these programs.

#%% ---------------------------------------------------
import pandas as pd
import numpy as np
import time
import sys

import graph_to_features as g2f

# setup
Libra_data = True        # True for Libra dataset, False for synthetic data

scenario = "egored"      # can be "egonet", "egored", "egonet+RW"

standard_IDs = True      # True if nodes are numbered successively from zero
# graph data file name
if Libra_data:
    base_name = 'Libra_bank_3months_graph'
else:
    base_name = 'G12'

# Random walk parameters
if Libra_data:
    prob_edge = None         # equal probabilities in choosing next node
    rwalk_len = 5            # length of the random walk
else:
    prob_edge = 'cum_amount' # probabilities proportional with 'cum_amount'
    rwalk_len = 10
rwalk_reps = 100             # number of random walks for each node

# Isolation Forest parameters
nr_tests = 5             # number of IF runs
contamination_rate = 0.1
number_of_trees = 200

#%% read graph (already processed from the list of transactions)
graph_filename = base_name + '.csv'
df_graph = pd.read_csv(graph_filename)
print(df_graph)

#%% ---------------------------------------------------
# Extract egonet features from graph
egonet_file_name = base_name + '_ego_features.csv'

try:                    # read from precomputed file if available
    node_features_ego = pd.read_csv(egonet_file_name)
except FileNotFoundError:    # if file not exists, create it (possibly time consuming operation)
    
    FULL_egonets = True # build full egonet, as for undirected graphs
    IN_egonets = False  # normal value is False, as out egonets are implicit in Networkx
                        # it is used only if FULL_egonets is False
    if Libra_data:
        summable_attr = ["nr_alerts", "nr_reports"]
    else:
        summable_attr = ["nr_alerts"]
    print("\nComputing egored features:")
    startTime = time.time()
    node_features_ego = g2f.graph_to_egonet_features(df_graph, FULL_egonets=FULL_egonets, IN_egonets=IN_egonets, \
                            summable_attributes=summable_attr, verbose=True)
    stopTime = time.time()
    print("Time egored features:", stopTime - startTime)

    # save feature file as csv
    node_features_ego.to_csv(egonet_file_name, index=False)

#%% ---------------------------------------------------
# Extract random walk features from graph

len_reps_name = '_L' + str(rwalk_len) + '_R' + str(rwalk_reps)

if prob_edge == None:
    rwalk_file_name = base_name + '_rwalk_features' + len_reps_name + '.csv'
else:
    rwalk_file_name = base_name + '_rwalk_features_prob' + len_reps_name + '.csv'

try:                    # read from precomputed file
    node_features_rwalk = pd.read_csv(rwalk_file_name)
except FileNotFoundError:    # if file not exists, create it (possibly time consuming operation)
    print("\nComputing RW features:")
    startTime = time.time()
    node_features_rwalk = g2f.graph_to_rwalk_features(
        df_graph, rwalk_len=rwalk_len, rwalk_reps=rwalk_reps, prob_edge=prob_edge, verbose=True)
    stopTime = time.time()
    print("Time RW features:", stopTime - startTime)

    # save feature file as csv
    node_features_rwalk.to_csv(rwalk_file_name, index=False)

#%% ---------------------------------------------------
# Define feature set and compute features that are derived from the already computed ones

if Libra_data:
    if scenario == "egonet":
        feature_list = ["f_degree_in", "f_degree_out", "f_amount_in", "f_amount_out",
                        "f_average_amount_in", "f_average_amount_out", "f_ego_edge_density"]
    elif scenario == "egored":
        feature_list =  ["f_degree_in", "f_degree_out", "f_amount_in", "f_amount_out",
                         "f_average_amount_in", "f_average_amount_out", "f_ego_edge_density",
                         "f_egored_degree_in_rel", "f_egored_degree_out_rel",
                         "f_egored_amount_in_rel", "f_egored_amount_out_rel",
                         "f_egored_average_amount_in", "f_egored_average_amount_out", "f_egored_edge_density"]
    elif scenario == "egonet+RW":
        feature_list = ["f_degree_in", "f_degree_out", "f_amount_in", "f_amount_out",
                        "f_average_amount_in", "f_average_amount_out", "f_ego_edge_density",
                        "f_rwalk_ring_max"]
    else:
        sys.exit("Wrong scenario")
else:       # synthetic data
    if scenario == "egonet":
        feature_list = ["f_degree_in", "f_degree_out", "f_amount_in", "f_amount_out", "f_ego_edge_density"]
    elif scenario == "egored":
        feature_list = ["f_degree_in", "f_degree_out", "f_amount_in", "f_amount_out", "f_ego_edge_density",
                        "f_egored_degree_in_rel", "f_egored_degree_out_rel",
                        "f_egored_amount_in_rel", "f_egored_amount_out_rel", "f_egored_edge_density"]
    elif scenario == "egonet+RW":
        feature_list = ["f_degree_in", "f_degree_out", "f_amount_in", "f_amount_out", "f_ego_edge_density",
                        "f_rwalk_ring_max"]
    else:
        sys.exit("Wrong scenario")
    
# this is the dataframe containing the desired feature values, ready for anomaly detection
node_features = g2f.build_node_features_df(feature_list,
                     [node_features_ego, node_features_rwalk]) # feature dataframe

#%% ---------------------------------------------------
# Run anomaly detection algorithm, here Isolation Forest

from pyod.models.iforest import IForest
from sklearn.utils import shuffle

N = len(node_features_ego)      # number of nodes
total_alerts = np.sum(node_features_ego["nr_alerts"])  # number of (weighted) alerts
tpr_a_average = np.zeros(N)
if Libra_data:  # same, for reports
    total_reports = np.sum(node_features_ego["nr_reports"])  # number of (weighted) reports
    tpr_r_average = np.zeros(N)

for t in range(nr_tests):
    shuffledDf = shuffle(node_features.copy())    # shuffle nodes to helf IF

    ids = np.array(shuffledDf["id"])              # save shuffled IDs

    X = shuffledDf.iloc[:,1:]                     # remove ID column
  
    # define and fit the detector
    startTime = time.time()

    IF_AD = IForest(n_estimators = number_of_trees, max_samples = "auto",
                    contamination = contamination_rate,
                    max_features = 1.0, n_jobs = -1)

    IF_AD.fit(X)

    stopTime = time.time()
    print("IF run", t, "time:", "{:.2f}".format(stopTime - startTime))
  
    iscore = np.argsort(-IF_AD.decision_scores_)    # sort decreasingly anomaly scores
    ID_a = ids[iscore]                              # the IDs of reported anomalies
    
    # true positive rate for alerts (anomalies, for synthetic graphs)
    if standard_IDs:        # if IDs numbered successively from zero
        ID_label = node_features_ego['nr_alerts'][ID_a]
    else:
        ID_label = np.zeros(N)
        for i in range(N):      # find weighted anomaly scores
            ID_label[i] = node_features_ego['nr_alerts'].loc[node_features_ego["id"] == ID_a[i]]
        
    tpr = np.cumsum(np.array(ID_label)) / total_alerts
    tpr_a_average += tpr

    # true positive rate for reports    
    if Libra_data:  # repeat the above operations for reports
        if standard_IDs:
            ID_label = node_features_ego['nr_reports'][ID_a]
        else:
            ID_label = np.zeros(N)
            for i in range(N):
                ID_label[i] = node_features_ego['nr_reports'].loc[node_features_ego["id"] == ID_a[i]]
        
        tpr = np.cumsum(np.array(ID_label)) / total_reports
        tpr_r_average += tpr

tpr_a_average = tpr_a_average / nr_tests
if Libra_data:
    tpr_r_average = tpr_r_average / nr_tests

#%% ---------------------------------------------------
# Show some results

TPR_milestones_perc = [0.1, 0.2, 0.5, 1]  # percentage in all nodes where to compute TPR values
AUC_milestones_perc = [1, 100]            # same, for AUC computation

print("\nStatistics for ALERTS")
print("Number of anomalous nodes:", np.sum(node_features_ego["nr_alerts"] > 0))
print("Weighted number of anomalies:", int(total_alerts))

p_perc = np.array(TPR_milestones_perc)/100*len(node_features_ego)
p_perc = p_perc.astype('int')
#print(p_perc)
print("True positives detected in first", *TPR_milestones_perc, "% anomalies")
#atpr = tpr_average[np.array(p_perc).astype('int')-1]
for i in range(len(p_perc)):
    print("{:.4f}".format(tpr_a_average[np.array(p_perc[i]).astype('int')]), end=' ')
print("")

a_perc = np.array(AUC_milestones_perc)/100*len(node_features_ego)
a_perc = a_perc.astype('int')
print("TPR AUC in first", *AUC_milestones_perc, "% anomalies")
for i in range(len(a_perc)):
    print("{:.4f}".format(np.average(tpr_a_average[:a_perc[i]])), end=' ')
print("")

import matplotlib.pyplot as plt
plt.plot(tpr_a_average)
plt.title('Alerts: True positive rate')
plt.grid()
plt.show()

#%% ---------------------------------------------------
# Same for reports, if Libra data

if Libra_data:
    print("\nSame statistics for REPORTS")
    
    print("Number of anomalous nodes:", np.sum(node_features_ego["nr_reports"] > 0))
    print("Weighted number of anomalies:", int(total_reports))

    print("True positives detected in first", *TPR_milestones_perc, "% anomalies")
    for i in range(len(p_perc)):
        print("{:.4f}".format(tpr_r_average[np.array(p_perc[i]).astype('int')]), end=' ')
    print("")

    print("TPR AUC in first", *AUC_milestones_perc, "% anomalies")
    for i in range(len(a_perc)):
        print("{:.4f}".format(np.average(tpr_r_average[:a_perc[i]])), end=' ')
    print("")

    import matplotlib.pyplot as plt
    plt.plot(tpr_r_average)
    plt.title('Reports: True positive rate')
    plt.grid()
    plt.show()

import pandas as pd 
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
from sklearn.metrics import confusion_matrix , classification_report
import joblib


columns = [
'duration',
'protocol_type',
'service',
'flag',
'src_bytes',
'dst_bytes',
'land',
'wrong_fragment',
'urgent',
'hot',
'num_failed_logins',
'logged_in',
'num_compromised',
'root_shell',
'su_attempted',
'num_root',
'num_file_creations',
'num_shells',
'num_access_files',
'num_outbound_cmds',
'is_host_login',
'is_guest_login',
'count',
'srv_count',
'serror_rate',
'srv_serror_rate',
'rerror_rate',
'srv_rerror_rate',
'same_srv_rate',
'diff_srv_rate',
'srv_diff_host_rate',
'dst_host_count',
'dst_host_srv_count',
'dst_host_same_srv_rate',
'dst_host_diff_srv_rate',
'dst_host_same_src_port_rate',
'dst_host_srv_diff_host_rate',
'dst_host_serror_rate',
'dst_host_srv_serror_rate',
'dst_host_rerror_rate',
'dst_host_srv_rerror_rate',
'attack',
'difficulty'
]

data = pd.read_csv(
    "dataset/KDDTrain+.txt",
    names=columns
)

print(data.head())

print(data.shape)

print(data.info())

print(data["attack"].value_counts())


print(
    data[['protocol_type' , 'service' , 'flag']].head()
)


print(data["attack"].value_counts())

protocol_encoder = LabelEncoder()
service_encoder = LabelEncoder()
flag_encoder = LabelEncoder()

data["protocol_type"] = protocol_encoder.fit_transform(
    data["protocol_type"]
)

data["service"] = service_encoder.fit_transform(
    data["service"]
)

data["flag"] = flag_encoder.fit_transform(
    data["flag"]
)

data["attack"] = data["attack"].apply(
    lambda x: "normal" if x == "normal" else "attack"
)

attack_encoder = LabelEncoder()

data["attack"] = attack_encoder.fit_transform(
    data["attack"]
)

selected_features = [
    "duration",
    "protocol_type",
    "service",
    "flag",
    "src_bytes",
    "dst_bytes"
]

X= data[selected_features]

y =data["attack"]

print(X.shape)
print(y.shape)

X_train , X_test , y_train , y_test = train_test_split(
    X ,
    y , 
    test_size = 0.2 , 
    random_state = 42
)

print(X_train.shape)
print(X_test.shape)

model = RandomForestClassifier(
    n_estimators = 100 , 
    random_state = 42
)

model.fit(X_train , y_train)

predictions = model.predict(X_test)

accuracy = accuracy_score(
    y_test, 
    predictions
)

print("Acuuracy:" , accuracy)

cm = confusion_matrix(
    y_test , predictions
)

print(cm)

print(classification_report(y_test , predictions))

joblib.dump(
    model ,
    "models/ids_model.pkl"
)

print("Model saved successfully")


joblib.dump(
    protocol_encoder,
    "models/protocol_encoder.pkl"
)

joblib.dump(
    service_encoder,
    "models/service_encoder.pkl"
)

joblib.dump(
    flag_encoder,
    "models/flag_encoder.pkl"
)

print(protocol_encoder.classes_)

print(service_encoder.classes_)

print(flag_encoder.classes_)
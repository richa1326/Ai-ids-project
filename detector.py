import joblib

model = joblib.load("models/ids_model.pkl")

protocol_encoder = joblib.load(
    "models/protocol_encoder.pkl"
)

service_encoder = joblib.load(
    "models/service_encoder.pkl"
)

flag_encoder = joblib.load(
    "models/flag_encoder.pkl"
)

duration = int(input("Duration: "))

protocol = input(
    "Protocol (tcp/udp/icmp): "
)

service = input("Service: ")

flag = input("Flag: ")

src_bytes = int(
    input("Source Bytes: ")
)

dst_bytes = int(
    input("Destination Bytes: ")
)

protocol = protocol_encoder.transform(
    [protocol]
)[0]

service = service_encoder.transform(
    [service]
)[0]

flag = flag_encoder.transform(
    [flag]
)[0]

sample = [[
    duration,
    protocol,
    service,
    flag,
    src_bytes,
    dst_bytes
]]

prediction = model.predict(sample)

if prediction[0] == 1:
    print("\nNORMAL TRAFFIC")
else:
    print("\nATTACK DETECTED")
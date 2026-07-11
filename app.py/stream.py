from confluent_kafka import Producer
from torchvision import datasets
import time
import pickle

test_data = datasets.CIFAR100(
    root="data",
    train=False,
    download=False
)
print("Dataset Downloaded!")

# This streamsh Images from the CIRFAR100 Dataset and sending them to a Kafka Broker

producer = Producer({'bootstrap.servers': 'localhost:9092'})

print("Producer Active!")

for image, _ in test_data:
    message = pickle.dumps({"image": image})
    producer.produce("images", message)
    print("Succesfully Uploaded")
    time.sleep(1)


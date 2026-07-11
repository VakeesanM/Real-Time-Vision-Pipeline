from confluent_kafka import Consumer
from model import predict
import pickle
from influxdb_client import InfluxDBClient, Point
from influxdb_client.client.write_api import SYNCHRONOUS

from datetime import datetime, timezone

# This page connects process the image from the consumer and uses the Pytorch Image Model to 
# classify each image and then sends both the raw integer and prediction value to the influx database

consumer = Consumer({
    'bootstrap.servers': 'localhost:9092',
    'group.id': "Image_Classifer",
    'auto.offset.reset': "earliest"
})

token = "hidden"
org = "VM"
bucket = "predictiondb"

client = InfluxDBClient(url="http://localhost:8086", token=token, org=org)
write_api = client.write_api(write_options=SYNCHRONOUS)


classes = ['apple', 'aquarium_fish', 'baby', 'bear', 'beaver', 'bed', 'bee', 'beetle', 'bicycle', 
           'bottle', 'bowl', 'boy', 'bridge', 'bus', 'butterfly', 'camel', 'can', 'castle', 'caterpillar', 
           'cattle', 'chair', 'chimpanzee', 'clock', 'cloud', 'cockroach', 'couch', 'crab', 'crocodile', 'cup', 
           'dinosaur', 'dolphin', 'elephant', 'flatfish', 'forest', 'fox', 'girl', 'hamster', 'house', 'kangaroo', 
           'keyboard', 'lamp', 'lawn_mower', 'leopard', 'lion', 'lizard', 'lobster', 'man', 'maple_tree', 'motorcycle', 
           'mountain', 'mouse', 'mushroom', 'oak_tree', 'orange', 'orchid', 'otter', 'palm_tree', 'pear', 'pickup_truck', 
           'pine_tree', 'plain', 'plate', 'poppy', 'porcupine', 'possum', 'rabbit', 'raccoon', 'ray', 'road', 'rocket', 
           'rose', 'sea', 'seal', 'shark', 'shrew', 'skunk', 'skyscraper', 'snail', 'snake', 'spider', 'squirrel', 'streetcar',
            'sunflower', 'sweet_pepper', 'table', 'tank', 'telephone', 'television', 'tiger', 'tractor', 'train', 'trout', 'tulip', 
            'turtle', 'wardrobe', 'whale', 'willow_tree', 'wolf', 'woman', 'worm']

consumer.subscribe(['images'])

print("Consumer is connected to broker")

while True:
    msg = consumer.poll(1.0)
    if msg is None:
        continue
    else:
        image = pickle.loads(msg.value())
        prediction = predict(image['image'])
        point = Point("prediction") \
            .tag("info", "Object Prediction") \
            .field("raw", int(prediction)) \
            .field("value", classes[prediction]) \
            .time(datetime.now(timezone.utc))

        write_api.write(bucket=bucket, org=org, record=point)
        print(prediction)

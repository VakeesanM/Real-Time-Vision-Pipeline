# Real-Time Image Classification Pipeline
 
A real-time image classification system that streams image data through Kafka, runs predictions using a PyTorch model, and visualizes results live on Grafana dashboards backed by InfluxDB.
 
## Demo

(https://youtu.be/R9j3T30_Trc)


## Architecture

### Setup
* Pytorch CNN Model Trained on Google Collab
* Kafka and Influxdb Images

### Live Architure

```
┌──────────┐      ┌──────────────┐      ┌────────────────┐      ┌───────────┐      ┌─────────┐
│  Source  │ ───> │ Kafka Producer│ ───> │ Kafka Consumer  │ ───> │ InfluxDB  │ ───> │ Grafana │
│  Images  │      │  (publishes)  │      │ + PyTorch Model │      │ (storage) │      │ (live   │
└──────────┘      └──────────────┘      │  (inference)    │      └───────────┘      │ graphs) │
                                          └────────────────┘                          └─────────┘
```

**Pipeline flow:**
1. **Producer** reads/streams images and publishes them to a Kafka topic
2. **Consumer** subscribes to the topic, feeds each image into the PyTorch classification model
3. **Predictions** (class, confidence, timestamp, metadata) are written to **InfluxDB**
4. **Grafana** queries InfluxDB and renders continuously updating dashboards

## Tech Stack
 
- **Model:** PyTorch (image classification)
- **Streaming:** Apache Kafka (producer/consumer)
- **Storage:** InfluxDB (time-series database)
- **Visualization:** Grafana

## Prerequisites
 
- Python 3.11
- Docker & Docker Compose
- PyTorch & torchvision
- Grafana
- Kafka & Confluent Kafka Docker Image
- Influxdb Docker Image

# Setup
 
### 1. Clone the repository
```bash
git clone https://github.com/VakeesanM/Real-Time-Vision-Pipeline.git
```
 
### 2. Install dependencies
```bash
pip install -r requirements.txt
```
 
### 3. Start infrastructure (Kafka, InfluxDB, Grafana)
```bash
docker-compose up -d
```
 
### 4. Configure environment variables
Create a `.env` file:
```env
KAFKA_BROKER=localhost:9092
KAFKA_TOPIC=image-stream
INFLUXDB_URL=http://localhost:8086
INFLUXDB_TOKEN=your-token
INFLUXDB_ORG=your-org
INFLUXDB_BUCKET=predictions
```
 
## Usage

### Start the producer (streams images)
```bash
python main.py
```
### View live results
Open Grafana at `http://localhost:3000` and load the **Image Classification Dashboard**.

# Drone IoT AI Project

A comprehensive drone simulation and control project integrating IoT technologies, AI-powered object detection, anomaly detection, and real-time telemetry using AirSim, YOLO, MQTT, and ThingsBoard.

## Features

- **Drone Simulation**: Full drone control and simulation using AirSim
- **Real-time Object Detection**: YOLOv8 integration for live object detection during flight
- **Anomaly Detection**: Machine learning-based anomaly detection for drone telemetry data
- **IoT Telemetry**: MQTT-based telemetry publishing to ThingsBoard dashboard
- **Battery Prediction**: AI models for battery life prediction
- **Safety Systems**: Automated safety protocols and manual control options

## Project Structure

```
Drone-IoT-AI-Project/
├── ai_model/                    # AI models and detection scripts
│   ├── anomaly_detection.py     # Isolation Forest for anomaly detection
│   ├── battery_prediction.py    # Battery life prediction model
│   ├── detect.py                # Object detection utilities
│   └── models/
│       └── drone_yolo.pt        # Pre-trained YOLO model
├── AirSim/                      # AirSim simulation configuration
│   ├── settings.json            # AirSim settings
│   └── Unreal/                  # Unreal Engine assets
├── backend/                     # Backend services
│   ├── docker-compose.yml       # Docker composition for services
│   └── flows/
│       └── flow.json            # Workflow definitions
├── config/                      # Configuration files
│   ├── mqtt_config.json         # MQTT broker configuration
│   └── thingsboard_config.json  # ThingsBoard dashboard config
├── dashboard/                   # Dashboard configurations
│   ├── telemetry_demo.json      # Demo telemetry data
│   └── widgets/                 # Dashboard widgets
├── scripts/                     # Python scripts for various functionalities
│   ├── capture_images.py        # Image capture utilities
│   ├── drone_control.py         # Basic drone control
│   ├── manual_control.py        # Manual drone operation
│   ├── mqtt_commands.py         # MQTT command handling
│   ├── mqtt_telemetry.py        # Telemetry publishing
│   ├── realtime_yolo.py         # Real-time YOLO detection
│   ├── safety_system.py         # Safety protocols
│   ├── send_mqtt.py             # MQTT message sending
│   ├── telemetry.py             # Telemetry collection
│   ├── test_flight.py           # Flight testing
│   ├── test_telemetry.py        # Telemetry testing
│   └── test_yolo.py             # YOLO testing
└── tests/                       # Unit tests
    ├── test_connection.py       # Connection tests
    └── test_mqtt.py             # MQTT functionality tests
```

## Prerequisites

- Python 3.8+
- AirSim (Unreal Engine simulation environment)
- MQTT Broker (e.g., Mosquitto)
- ThingsBoard IoT Platform

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/your-username/drone-iot-ai-project.git
   cd drone-iot-ai-project
   ```

2. Install Python dependencies:
   ```bash
   pip install airsim paho-mqtt ultralytics scikit-learn opencv-python numpy
   ```

3. Set up AirSim environment:
   - Install Unreal Engine
   - Configure AirSim settings in `AirSim/settings.json`

4. Configure MQTT and ThingsBoard:
   - Update `config/mqtt_config.json` with your MQTT broker details
   - Update `config/thingsboard_config.json` with ThingsBoard credentials

5. Start backend services:
   ```bash
   cd backend
   docker-compose up -d
   ```

## Usage

### Basic Drone Control
```python
python scripts/drone_control.py
```

### Real-time Object Detection
```python
python scripts/realtime_yolo.py
```

### Telemetry Publishing
```python
python scripts/mqtt_telemetry.py
```

### Anomaly Detection
```python
python ai_model/anomaly_detection.py
```

## Configuration

### AirSim Settings
Modify `AirSim/settings.json` to configure simulation parameters:
```json
{
  "SettingsVersion": 1.2,
  "SimMode": "Multirotor",
  "Vehicles": {
    "Drone1": {
      "VehicleType": "SimpleFlight",
      "AutoCreate": true
    }
  }
}
```

### MQTT Configuration
Update `config/mqtt_config.json`:
```json
{
  "broker": "localhost",
  "port": 1883,
  "username": "your_username",
  "password": "your_password"
}
```

### ThingsBoard Configuration
Update `config/thingsboard_config.json`:
```json
{
  "host": "your-thingsboard-host.com",
  "access_token": "your_access_token"
}
```

## Testing

Run the test suite:
```bash
python -m pytest tests/
```

Individual test files:
- `tests/test_connection.py`: Test AirSim connection
- `tests/test_mqtt.py`: Test MQTT functionality

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- AirSim by Microsoft for drone simulation
- YOLOv8 by Ultralytics for object detection
- ThingsBoard for IoT dashboard
- Scikit-learn for machine learning algorithms

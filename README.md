# Rideau Canal Sensor Simulation

## Student Information

- Name: Henok Abraha
- Student ID: 41292622
- Course: CST8916
- Semester: Fall 2026
- Institution: Algonquin College

## 1. Overview

This Python application simulates three IoT sensors monitoring ice and weather conditions at the Rideau Canal Skateway in Ottawa.

The simulated sensors send JSON telemetry to Azure IoT Hub approximately every 10 seconds.

This project uses simulated data for educational purposes.

## 2. Technologies Used

- Python 3
- Azure IoT Device SDK
- python-dotenv
- Azure IoT Hub
- JSON
- Git and GitHub

## 3. Sensor Locations

| Device ID | Location | Ice Thickness Range | Surface Temperature Range |
|---|---|---|---|
| dows-lake | Dow's Lake | 30-38 cm | -8 to -3C |
| fifth-avenue | Fifth Avenue | 25-29 cm | -1.8 to 0C |
| nac | NAC | 18-24 cm | -1 to 2C |

These ranges were selected to demonstrate Safe, Caution and Unsafe conditions.

Each sensor also generates snow accumulation and external temperature readings.

## 4. Prerequisites

- Python 3 installed
- Azure subscription
- Azure IoT Hub
- Three registered IoT devices
- Device connection strings
- Git

## 5. Installation

Clone the repository:

```bash
git clone https://github.com/Henok-Abraha/rideau-canal-sensor-simulation.git

cd rideau-canal-sensor-simulation
```

Create a Python virtual environment:

```bash
python3 -m venv .venv
```

Activate the virtual environment:

```bash
source .venv/bin/activate
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

## 6. Configuration

Create an Azure IoT Hub and register the following devices:

- dows-lake
- fifth-avenue
- nac

Copy the primary connection string for each device.

Create an environment file:

```bash
cp .env.example .env
```

Configure the following variables:

```env
DOWS_LAKE_CONNECTION_STRING=""
FIFTH_AVENUE_CONNECTION_STRING=""
NAC_CONNECTION_STRING=""
```

Replace the empty values with the actual device connection strings.

The .env file is excluded from GitHub to protect sensitive credentials.

## 7. Usage

Start the simulator:

```bash
python sensor_simulator.py
```

The application connects all three devices to Azure IoT Hub and starts sending telemetry.

Example terminal output:

```text
Connected: Dow's Lake
Connected: Fifth Avenue
Connected: NAC

Starting Rideau Canal sensor simulation...
```

Run the simulator for at least 30 minutes to generate sufficient data for testing.

To stop the simulator, press Ctrl+C.

The application shuts down the IoT device clients before exiting.

## 8. Code Structure

### sensor_simulator.py

The main Python script contains the sensor configuration, data generation and IoT communication logic.

### generate_data(sensor)

This function generates random sensor readings based on the configured ranges for each location.

It also adds the device ID, location and current UTC timestamp.

### main()

This function:

1. Loads the device connection strings.
2. Creates IoT Hub device clients.
3. Connects each device to Azure IoT Hub.
4. Generates sensor readings.
5. Converts the readings into JSON messages.
6. Sends messages to Azure IoT Hub.
7. Waits 10 seconds before repeating.
8. Disconnects the clients when the application stops.

### requirements.txt

Contains the Python dependencies required to run the simulator.

### .env.example

Provides an example of the required environment variables without exposing credentials.

### .gitignore

Prevents sensitive files, virtual environments and temporary files from being uploaded to GitHub.

## 9. Sensor Data Format

Each message contains the following fields:

| Field | Data Type | Description |
|---|---|---|
| deviceId | String | Unique IoT device identifier |
| location | String | Sensor location |
| timestamp | String | UTC timestamp in ISO 8601 format |
| iceThickness | Number | Ice thickness in cm |
| surfaceTemperature | Number | Ice surface temperature in Celsius |
| snowAccumulation | Number | Snow accumulation in cm |
| externalTemperature | Number | External temperature in Celsius |

### Example JSON Message

```json
{
  "deviceId": "dows-lake",
  "location": "Dow's Lake",
  "timestamp": "2026-12-10T20:30:00+00:00",
  "iceThickness": 34.25,
  "surfaceTemperature": -5.42,
  "snowAccumulation": 3.15,
  "externalTemperature": -8.20
}
```

The example represents simulated sensor data.

## 10. Data Flow

Python Sensor Simulator
    |
    v
Azure IoT Hub
    |
    v
Azure Stream Analytics
    |
    +----> Azure Cosmos DB
    |
    +----> Azure Blob Storage

The simulator is responsible for generating and sending raw sensor data.

Aggregation and safety classification are performed by Azure Stream Analytics.

## 11. Troubleshooting

### Invalid Connection String

If the application reports an invalid connection string, verify that the .env file contains the complete device connection string from Azure IoT Hub.

Do not use placeholder values.

### Missing Python Dependencies

Run:

```bash
pip install -r requirements.txt
```

Make sure the virtual environment is activated.

### Connection Failure

Check the following:

- Internet connection
- IoT Hub hostname
- Device connection string
- Device registration status
- Azure IoT Hub availability

### No Messages in Azure IoT Hub

Make sure the simulator is running and check the IoT Hub metrics in Azure Portal.

### No Data in Cosmos DB

Verify that the Stream Analytics job is running.

Wait for the 5-minute aggregation window to complete.

### IoT Hub Quota

Monitor the daily message quota when using the Free F1 tier.

Stop the simulator when it is no longer required.

## 12. Security

- Device connection strings are stored in environment variables.
- Each sensor uses its own device identity.
- Sensitive credentials are not committed to GitHub.
- The simulator uses Azure IoT SDK for device communication.

## 13. AI Tools Used

ChatGPT was used to generate the initial Python simulator, assist with troubleshooting and prepare documentation.

I configured the Azure IoT Hub devices, installed dependencies, configured connection strings, executed the simulator and verified that telemetry was received.

## 14. Related Repositories

- [Main Project Documentation](https://github.com/Henok-Abraha/rideau-canal-monitoring)
- [Web Dashboard](https://github.com/Henok-Abraha/rideau-canal-dashboard)

## 15. References

- https://www.python.org/
- https://learn.microsoft.com/azure/iot-hub/
- https://github.com/Azure/azure-iot-sdk-python
- https://pypi.org/project/python-dotenv/
# rideau-canal-sensor-simulation

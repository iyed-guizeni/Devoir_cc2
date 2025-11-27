# Energy Meter IoT Project

This project simulates an energy meter using Python and MQTT, sending telemetry data to ThingsBoard Cloud. It demonstrates how to emulate a smart energy meter for IoT applications, including remote energy counter reset via RPC.

## Features

- Simulates voltage, current, power, and energy consumption (kWh)
- Publishes telemetry data to ThingsBoard Cloud using MQTT
- Supports remote reset of energy counter via ThingsBoard RPC

## How It Works

- The script generates random voltage and current values, calculates power and energy consumption, and sends these as telemetry every 5 seconds.
- It listens for RPC requests from ThingsBoard to reset the energy counter.

## Requirements

- Python 3.x
- `paho-mqtt` library

Install dependencies:

```
pip install paho-mqtt
```

## Setup

1. Get a device token from ThingsBoard Cloud and replace `ACCESS_TOKEN` in `energy_meter.py`.
2. Run the script:

```
python energy_meter.py
```

3. View telemetry and control the device from your ThingsBoard dashboard.

## File Overview

- `energy_meter.py`: Main simulation and MQTT client code.

## Customization

- Change the simulation parameters or add more telemetry fields as needed.
- Integrate with real sensors for actual hardware deployment.

## License

This project is for educational and demonstration purposes.

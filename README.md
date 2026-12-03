# AI Industrial Machine Fault Predictor

Building AI course project — educational predictive maintenance prototype.

## Summary
A supervised machine learning model classifies simulated motor sensor readings as normal operation or potential fault.

## Background
Unexpected motor failures can cause downtime and maintenance costs. This project explores how sensor data could help maintenance staff identify abnormal operation earlier.

## How is it used?
Run the Python program and enter temperature (degrees Celsius), vibration (mm/s) and speed (RPM). The model prints a predicted class. Maintenance students and technicians are the intended demonstration users.

## Data sources and AI methods
The included CSV contains 240 synthetic observations generated with a fixed random seed. Labels are simulated, not measured failures. A Random Forest classifier learns from 75% of the observations and is evaluated on the remaining 25%, using a stratified split. The reported accuracy measures performance only on this simulated dataset.

## Getting started
Install Python, then run:

```sh
pip install -r requirements.txt
python main.py
```

Example inputs: 55, 2.5, 1450 for a typical simulated normal motor; 85, 8, 1200 for a typical simulated fault.

## Challenges and limitations
Real motors vary in load, rated speed, sensor placement and operating temperature. Synthetic labels cannot establish real-world reliability. False alarms and missed faults are possible. The model does not predict remaining useful life, and must not control equipment or replace safety systems. No real sensor data has been collected.

## What next?
Collect authorized, labeled sensor data from a test motor, validate across different operating conditions, compare models and evaluate false negatives. A future PLC interface could display advisory predictions without controlling safety functions.

## Acknowledgments
Inspired by the Building AI course and industrial predictive maintenance. Uses Python and scikit-learn. AI assistance was used to draft the prototype and documentation.

## License
No reuse license has been selected yet. The project owner can choose one before publication.

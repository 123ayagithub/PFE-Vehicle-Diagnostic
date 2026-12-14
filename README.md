# Intelligent Vehicle Diagnostic Platform

### CAN Bus Monitoring, Signal Decoding and Intelligent Anomaly Detection for Electric Vehicles

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![C++](https://img.shields.io/badge/C%2B%2B-00599C?logo=cplusplus&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)
![ESP32](https://img.shields.io/badge/ESP32-Embedded%20Systems-green)
![CAN](https://img.shields.io/badge/Protocol-CAN-orange)
![Machine Learning](https://img.shields.io/badge/ML-Isolation%20Forest-blueviolet)

## Project Overview

This project presents the design and development of an intelligent diagnostic platform for monitoring and analyzing CAN (Controller Area Network) bus communications in electric vehicles.

Developed as part of a final-year engineering internship at Capgemini Engineering, the platform combines embedded systems, automotive communication, data processing, and machine learning.

The solution supports three complementary data sources:

- Real-world CAN data from a Nissan LEAF e+.
- A software-based CAN frame simulator.
- A physical CAN test bench based on ESP32, MCP2515, and Robotell USB-CAN.

The main objective is to provide a unified platform for CAN data acquisition, signal decoding, diagnostic analysis, anomaly detection, and interactive visualization.

## Key Features

- **CAN Bus Monitoring:** Acquisition and analysis of CAN communication frames.
- **CAN Frame Decoding:** Conversion of raw CAN frames into meaningful vehicle signals using DBC files.
- **Real-Time Data Visualization:** Interactive monitoring of CAN frames and decoded signals.
- **Rule-Based Diagnostics:** Detection of abnormal signal values and communication irregularities using predefined rules.
- **AI-Based Anomaly Detection:** Identification of atypical data patterns using the Isolation Forest algorithm.
- **Software Simulation:** Generation of normal and abnormal CAN communication scenarios.
- **Hardware Integration:** CAN frame transmission and acquisition using an embedded test bench.
- **Data Analysis:** Filtering, normalization, processing, and analysis of CAN data.
- **Report Export:** Export of diagnostic results in CSV and PDF formats.

## System Architecture

```mermaid
flowchart TD
    A[Real CAN Dataset] --> D[Data Acquisition]
    B[Software Simulator] --> D
    C[Hardware CAN Test Bench] --> D
    D --> E[Data Normalization]
    E --> F[DBC Decoding]
    F --> G[Rule-Based Diagnostics]
    F --> H[Isolation Forest]
    G --> I[Diagnostic Results]
    H --> I
    I --> J[Streamlit Dashboard]
    J --> K[CSV and PDF Export]
```

## Technologies & Tools

| Category | Technologies |
|---|---|
| Programming Languages | Python, C/C++ |
| User Interface | Streamlit |
| Data Processing | Pandas |
| Data Visualization | Plotly, Matplotlib |
| CAN Communication | python-can |
| CAN Signal Decoding | Cantools |
| Machine Learning | Scikit-learn, Isolation Forest |
| Automotive Protocol | CAN Bus |
| Vehicle Database | Nissan LEAF ZE1 DBC |
| Embedded Hardware | ESP32, MCP2515, TJA1050 |
| Hardware Interface | Robotell USB-CAN |

## Project Structure

```
PFE-Vehicle-Diagnostic/
│
├── app/
├── config/
│   └── dbc/
│       └── nissan_leaf/
├── data/
├── models/
│   └── trained/
├── src/
└── README.md
```

## Project Objectives

- Develop a modular platform for intelligent vehicle diagnostics.
- Acquire and decode CAN communication data from multiple sources.
- Implement rule-based and machine learning-based anomaly detection.
- Integrate and validate an embedded CAN communication test bench.
- Provide an interactive interface for monitoring and analyzing vehicle data.
- Validate the complete hardware-software diagnostic pipeline.

## Testing & Validation

The platform was functionally validated using real-world CAN datasets, software-generated scenarios, and a physical CAN test bench.

The validation covered CAN frame acquisition, DBC decoding, anomaly detection, hardware-software integration, and diagnostic visualization.

## Academic Project

- **Project Type:** Final-Year Engineering Project (PFE)
- **Company:** Capgemini Engineering
- **Engineering School:** ESPRIT School of Engineering
- **Specialization:** Embedded Systems and Software Engineering
- **Field:** Automotive Embedded Systems, Data Processing and Artificial Intelligence
- **Year:** 2026

## Author

**Aya Kthiri**

Embedded Systems and Software Engineer

## Confidentiality

The publication of source code, datasets, and technical documentation is subject to applicable confidentiality and intellectual property requirements.


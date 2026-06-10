# Cybersecurity Log Monitoring Dashboard

## Overview

The Cybersecurity Log Monitoring Dashboard is a Python-based security monitoring application that analyzes authentication logs to identify suspicious activity. The project simulates a basic Security Operations Center (SOC) workflow by detecting brute-force login attempts, generating security alerts, and visualizing potential threats through an interactive dashboard.

## Features

- Upload and analyze authentication log files
- Detect repeated failed login attempts
- Identify potential brute-force attacks
- Assign severity levels to security incidents
- Generate downloadable incident reports
- Visualize failed login attempts by IP address
- Display attacker locations on an interactive map
- Show real-time security metrics and summaries

## Technologies Used

- Python
- Streamlit
- Pandas
- PyDeck

## Project Structure

```
cyber-log-monitor/
│
├── app.py
├── sample_logs.csv
├── requirements.txt
├── README.md
```

## Installation

### Clone Repository

```bash
git clone <repository-url>
cd cyber-log-monitor
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Application

```bash
streamlit run app.py
```

The application will open in your browser at:

```
http://localhost:8501
```

## Sample Security Events Detected

- Multiple failed login attempts
- Suspicious authentication behavior
- Potential brute-force attacks
- High-risk login activity

## Dashboard Components

### Security Metrics
- Total Logs
- Failed Logins
- Successful Logins

### Alerting Engine
- Detects repeated failed logins
- Assigns severity levels
- Generates incident alerts

### Threat Visualization
- Failed login chart
- Attacker location map
- Incident report export

## Severity Classification

| Failed Attempts | Severity |
|---------------|----------|
| 3-4 | Medium |
| 5+ | High |

## Resume Description

Developed a cybersecurity log monitoring dashboard using Python, Streamlit, and Pandas to analyze authentication logs, detect brute-force login attempts, generate security alerts, and visualize threat activity through interactive dashboards and attacker location mapping.

## Future Improvements

- Integration with SIEM platforms
- Real-time log ingestion
- IP geolocation APIs
- Email alerting
- User authentication
- Threat intelligence feeds

## Author

Krithika Turaka
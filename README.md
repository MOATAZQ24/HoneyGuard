# HoneyGuard 🍯🛡️

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Docker](https://img.shields.io/badge/Docker-Deception-blue.svg)](https://www.docker.com/)
[![Security](https://img.shields.io/badge/Security-Honeypot-red.svg)](#)
[![Developer](https://img.shields.io/badge/Developer-MOATAZQ24-orange.svg)](#)

## 📖 Overview
**HoneyGuard** is a modular, low-to-medium interaction honeypot framework designed to deceive attackers, capture malicious payloads, and gather actionable threat intelligence. Developed by **MOATAZQ24**, it allows security teams to deploy deceptive services across their network to detect unauthorized lateral movement and profile attacker techniques in a controlled environment.

This project provides a flexible platform for creating custom honeypots, enabling the collection of valuable insights into attacker methodologies without exposing real production systems. Its modular design facilitates easy extension with new deceptive services and integration with existing security ecosystems.

## ✨ Key Features

| Feature | Description |
| :--- | :--- |
| **Multi-Service Emulation** | Supports emulation of various network services (e.g., SSH, Redis, Telnet, HTTP) to lure and deceive attackers. |
| **Payload Capture** | Logs every interaction, including commands executed, credentials attempted, and binary payloads uploaded by attackers, for in-depth analysis. |
| **Plugin Architecture** | A highly extensible design that allows for easy addition of new deceptive services and interaction logic via Python plugins. |
| **Dynamic Interaction** | Configurable response levels, ranging from static banners to interactive fake shells, to control the engagement depth with attackers. |
| **Threat Intel Integration** | Automatic extraction and export of Indicators of Compromise (IOCs) to platforms like MISP, STIX/TAXII, and AlienVault for broader threat intelligence sharing. |
| **Real-time Alerts** | Instant notifications when a deceptive service is accessed or a suspicious interaction occurs, enabling rapid response. |

## 🚀 Installation

### Prerequisites
To deploy HoneyGuard, ensure you have the following installed:
- **Docker**: For containerizing the honeypot services.
- **Docker Compose**: For orchestrating the multi-service honeypot deployment.
- **Python 3.11+**: Required for running the HoneyGuard core and plugins.

### Quick Start Deployment
Follow these steps to quickly set up and run HoneyGuard:

1. **Clone the Repository**
   Start by cloning the HoneyGuard repository from GitHub:
   ```bash
   git clone https://github.com/MOATAZQ24/HoneyGuard.git
   cd HoneyGuard
   ```

2. **Configure Services**
   Edit the `config/services.json` file to enable and customize the deceptive listeners you wish to deploy. This file defines which honeypot services will be active and on which ports.

3. **Launch the Deception Node**
   Use Docker Compose to build and start the HoneyGuard services:
   ```bash
   docker-compose -f docker/docker-compose.yml up -d
   ```
   This command will deploy the honeypot services and the Intel API in detached mode.

4. **Monitor Activity**
   You can access the HoneyGuard Intel API to retrieve captured data and monitor activity:
   ```bash
   curl http://localhost:9000/api/v1/intel/top-ips
   ```

## ⚙️ Configuration
Deception settings and service definitions for HoneyGuard are managed in the `config/services.json` file. This JSON file allows for granular control over each honeypot service.

**`config/services.json` Overview**

| Key | Type | Description | Example Value |
| :--- | :--- | :--- | :--- |
| `project` | `string` | Name of the project. | `HoneyGuard` |
| `developer` | `string` | The developer of the project. | `MOATAZQ24` |
| `description` | `string` | A brief description of the configuration. | `Deceptive Service Configuration` |
| `services[]` | `array` | An array of objects, each defining a honeypot service. | `[ { ... } ]` |
| `services[].name` | `string` | A unique name for the honeypot service. | `SSH-Deception` |
| `services[].port` | `integer` | The network port the honeypot will listen on. | `2222` |
| `services[].protocol` | `string` | The network protocol (`tcp`, `udp`, `http`). | `tcp` |
| `services[].plugin` | `string` | The name of the Python plugin module to use for emulation (e.g., `ssh_emulator`). | `ssh_emulator` |
| `services[].interaction_level` | `string` | Level of interaction with attackers (`low`, `medium`, `high`). | `medium` |
| `services[].enabled` | `boolean` | Set to `true` to enable this honeypot service. | `true` |
| `services[].description` | `string` | A brief description of the service. | `Emulates an OpenSSH 8.2 server...` |
| `logging.level` | `string` | Logging verbosity (`DEBUG`, `INFO`, `WARNING`, `ERROR`). | `DEBUG` |
| `logging.format` | `string` | Output format for logs (`json`, `text`). | `json` |
| `logging.output_file` | `string` | Path to the file where activity logs will be stored. | `./data/honeyguard_activity.log` |
| `logging.console_output` | `boolean` | Set to `true` to also print logs to the console. | `true` |

## 📡 API Reference
HoneyGuard provides a RESTful Intelligence API for retrieving captured threat intelligence from the honeypot network. The API documentation is available at `http://localhost:9000/docs` after deployment.

### Key Endpoints

| Method | Endpoint | Description | Example Usage |
| :--- | :--- | :--- | :--- |
| `GET` | `/api/v1/intel/top-ips` | Fetches a list of the most active attacker IP addresses that have interacted with the honeypots, including hit counts and geographical information. | `curl http://localhost:9000/api/v1/intel/top-ips` |
| `GET` | `/api/v1/intel/payloads` | Retrieves the most recently captured commands, credentials, or malicious payloads from honeypot interactions. | `curl http://localhost:9000/api/v1/intel/payloads?limit=5` |
| `GET` | `/api/v1/intel/stats` | Provides aggregated statistics about the HoneyGuard honeypot network, such as active nodes, total events captured, and unique attackers. | `curl http://localhost:9000/api/v1/intel/stats` |

## 🤖 Automation
HoneyGuard includes scripts to automate the extraction and export of threat intelligence.

- **`scripts/export_feeds.py`**: This script automates the extraction of Indicators of Compromise (IOCs) from HoneyGuard activity logs and exports them to external threat intelligence platforms like MISP or STIX/TAXII servers.
  ```bash
  python3 scripts/export_feeds.py
  ```

- **Log Rotation**: (Placeholder) Implement log rotation strategies to manage the size of activity logs, ensuring long-term data retention without consuming excessive disk space.
  ```bash
  # Example: logrotate -f /etc/logrotate.d/honeyguard
  ```

## 📊 Dashboard & Monitoring
HoneyGuard activity can be monitored via its Intel API or integrated into existing SIEMs and security dashboards for comprehensive visibility.

- **Attacker Profiling**: Analyze captured data to profile attacker tools, techniques, and procedures (TTPs), gaining insights into their methods.
- **Alerting**: Integrate with SIEMs or notification services (e.g., Slack, PagerDuty) to receive real-time alerts when honeypots are engaged.

*(Placeholder for a dashboard screenshot or architectural diagram:)*

![HoneyGuard Honeypot Dashboard](docs/images/honeypot_dashboard.png)
*Figure 1: Placeholder for a HoneyGuard dashboard visualizing honeypot interactions and threat intelligence.* 

*(Placeholder for a workflow diagram:)*

![HoneyGuard Deception Network](docs/diagrams/deception_network.drawio.drawio.png)
*Figure 2: Conceptual diagram of a HoneyGuard deception network deployment.* 

## 🤝 Contribution
HoneyGuard is developed and maintained by **MOATAZQ24**. Contributions for new service plugins, enhanced interaction logic, or integrations with additional threat intelligence platforms are highly encouraged. Please follow the standard fork-and-pull-request workflow on GitHub.

## 📄 License
This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for full details.


<div align="center">

# GAS STATION QUEUE OPTIMIZATION SIMULATOR

### Discrete-Event Simulation for Intelligent Pump Capacity Planning

**A Simulation-Based Approach to Queue Management and Resource Optimization**

</div>

---

# Table of Contents

1. [Project Overview](#1-project-overview)
2. [Problem Statement](#2-problem-statement)
3. [Project Objectives](#3-project-objectives)
4. [Simulation Methodology](#4-simulation-methodology)
5. [System Workflow](#5-system-workflow)
6. [System Architecture](#6-system-architecture)
7. [Simulation Parameters](#7-simulation-parameters)
8. [Performance Metrics](#8-performance-metrics)
9. [Experimental Results](#9-experimental-results)
10. [Technology Stack](#10-technology-stack)
11. [Project Structure](#11-project-structure)
12. [Installation and Setup](#12-installation-and-setup)
13. [Running the Application](#13-running-the-application)
14. [Testing and Validation](#14-testing-and-validation)
15. [Team Organization](#15-team-organization)
16. [Development Timeline](#16-development-timeline)
17. [Documentation](#17-documentation)
18. [Project Limitations](#18-project-limitations)
19. [Conclusion](#19-conclusion)

---

# 1. Project Overview

The **Gas Station Queue Optimization Simulator** is a web-based application developed using Python and Flask to simulate vehicle movement through a gas station.

The project applies **Discrete-Event Simulation (DES)** to model:

- Vehicle arrivals.
- Fueling service times.
- Customer waiting queues.
- Fuel pump availability.
- Service completion and vehicle departure.

The simulator evaluates different configurations, from **1 to 8 fuel pumps**, to determine the minimum number of pumps required to satisfy a predefined waiting-time target.

The system also provides performance indicators to help analyze queue behavior and resource utilization.

# 2. Problem Statement

Gas stations must determine the appropriate number of fuel pumps to handle incoming vehicles efficiently.

An insufficient number of pumps can cause:

- Long waiting times.
- Queue congestion.
- Poor customer experience.

An excessive number of pumps can cause:

- Unnecessary resource utilization.
- Low pump occupancy.
- Increased operational costs.

The main challenge is finding a balance between customer waiting time and available resources.

**Proposed Solution:**

Develop a simulation system that evaluates multiple pump configurations under the same operating assumptions and identifies the most efficient configuration based on measured performance.

# 3. Project Objectives

The project aims to:

1. Simulate vehicle arrivals using probability distributions.
2. Model fueling service times.
3. Implement a First Come, First Served (FCFS) queue.
4. Manage multiple fuel pumps.
5. Apply Discrete-Event Simulation.
6. Compare configurations from 1 to 8 pumps.
7. Run multiple independent replications.
8. Calculate waiting time and pump utilization.
9. Analyze average and maximum queue length.
10. Recommend the smallest qualifying pump configuration.

# 4. Simulation Methodology

The project uses **Discrete-Event Simulation** to represent the behavior of a gas station as a sequence of events.

## 4.1 Vehicle Arrival Model

Vehicle arrivals are modeled using a:

**Poisson Process**

The time between consecutive arrivals follows an:

**Exponential Distribution**

This model represents randomly occurring vehicle arrivals.

## 4.2 Service-Time Model

Fueling service time is modeled using a:

**Triangular Distribution**

The distribution requires three parameters:

| Parameter | Description |
|---|---|
| Minimum | Minimum possible service time |
| Mode | Most likely service time |
| Maximum | Maximum possible service time |

## 4.3 Queue Management

The system uses:

**First Come, First Served (FCFS)**

The first vehicle arriving in the queue receives service first.

When a pump becomes available, the next waiting vehicle is assigned to it.

## 4.4 Discrete-Event Simulation

The simulation engine processes events according to their scheduled occurrence time.

The main events are:

- Arrival
- Service Start
- Service End
- Departure

## 4.5 Replications

Each pump configuration is evaluated through multiple replications.

This reduces dependence on a single random experiment and allows more reliable comparisons between scenarios.

# 5. System Workflow

The system follows the workflow below:

```text
          User Configuration
                  |
                  v
          Simulation Parameters
                  |
                  v
           Vehicle Arrivals
                  |
                  v
             Event Calendar
                  |
                  v
              FCFS Queue
                  |
                  v
             Pump Manager
                  |
                  v
             Fueling Service
                  |
                  v
           Service Completion
                  |
                  v
             Vehicle Departure
                  |
                  v
           Experiment Runner
                  |
                  v
          Performance Analysis
                  |
                  v
          Capacity Recommendation
```

## Workflow Description

| Stage | Description |
|---|---|
| 1. Scenario Setup | Configure arrival rate, service time, simulation duration, and replications |
| 2. Arrival Generation | Generate vehicle arrival events |
| 3. Event Processing | Process the next scheduled event |
| 4. Queue Management | Organize vehicles using FCFS |
| 5. Pump Allocation | Assign vehicles to available pumps |
| 6. Service Completion | Complete fueling and release the pump |
| 7. Experiment Execution | Repeat the simulation for different pump counts |
| 8. Performance Analysis | Calculate and compare performance metrics |
| 9. Recommendation | Identify the smallest configuration satisfying the target |

# 6. System Architecture

The application is organized into three main layers.

## 6.1 Frontend Layer

Responsible for user interaction and result visualization.

Main technologies:

- HTML
- CSS
- JavaScript

Responsibilities:

- Display simulation settings.
- Accept user inputs.
- Allow pump configuration selection.
- Trigger simulation requests.
- Display results and performance indicators.

## 6.2 Backend Layer

Responsible for application logic and communication.

Main technology:

- Python
- Flask

Responsibilities:

- Receive simulation parameters.
- Validate user inputs.
- Execute simulation operations.
- Return results through JSON responses.
- Handle application errors.

## 6.3 Simulation Layer

Responsible for the mathematical and operational model.

Main components:

- Arrival Model
- Service-Time Model
- Event Calendar
- Simulation Engine
- Queue Manager
- Pump Manager
- Experiment Runner
- Performance Metrics

# 7. Simulation Parameters

The documented baseline experiment uses the following settings:

| Parameter | Value |
|---|---:|
| Arrival rate | 0.85 cars/minute |
| Minimum service time | 2 minutes |
| Most likely service time | 3.5 minutes |
| Maximum service time | 6 minutes |
| Simulation duration | 480 minutes |
| Number of replications | 30 |
| Random seed | 42 |
| Pump configurations | 1–8 |
| Waiting-time target | 2 minutes |

All simulation time values are expressed in minutes.

# 8. Performance Metrics

The simulator evaluates each scenario using the following indicators:

| Metric | Description |
|---|---|
| Average Waiting Time | Average time vehicles wait before service starts |
| Pump Utilization | Percentage of time pumps are occupied |
| Average Queue Length | Average number of waiting vehicles |
| Maximum Queue Length | Maximum number of vehicles waiting |
| Cars Served | Number of vehicles completing service |
| Idle Time | Time during which pumps are not occupied |

## Pump Selection Criterion

The objective is to select the smallest pump configuration that satisfies:

**Average Waiting Time ≤ 2 Minutes**

The recommendation must be based on the simulation results rather than a predetermined pump count.

# 9. Experimental Results

The documented baseline experiment produced the following recommendation:

## Recommended Configuration

| Performance Indicator | Result |
|---|---:|
| Recommended Pumps | 5 |
| Mean Waiting Time | 0.3883 minutes |
| Upper 95% Confidence Bound | 0.4427 minutes |
| Target Waiting Time | 2 minutes |

## Comparison

**Four Pumps**

- Upper 95% confidence bound: 2.2497 minutes.
- Exceeds the 2-minute target.
- Does not satisfy the conservative selection criterion.

**Five Pumps**

- Upper 95% confidence bound: 0.4427 minutes.
- Satisfies the 2-minute target.
- Represents the smallest qualifying configuration in the documented baseline.

## Experiment Output

Generated experiment results are stored in:

```text
results/
├── scenario_results.csv
└── comparison_summary.json
```

These files contain scenario-level results and comparison summaries.

> Important: These results are simulation outputs under the specified assumptions, not measurements collected from an operating gas station.

# 10. Technology Stack

| Category | Technology |
|---|---|
| Programming Language | Python |
| Backend Framework | Flask |
| Frontend Structure | HTML |
| Styling | CSS |
| Client-Side Logic | JavaScript |
| Simulation Approach | Discrete-Event Simulation |
| Arrival Model | Poisson Process |
| Inter-arrival Model | Exponential Distribution |
| Service Model | Triangular Distribution |
| Queue Discipline | FCFS |
| Testing | Pytest |
| Version Control | Git and GitHub |
| Deployment | Vercel |

# 11. Project Structure

The repository is organized into separate application, simulation, testing, documentation, and results components.

```text
Gas-Station-Queue-Optimization/
    ├── .github/
    │   ├── ISSUE_TEMPLATE/
    │   │   ├── bug_report.yml
    │   │   ├── config.yml
    │   │   └── feature_request.yml
    │   ├── workflows/
    │   │   └── tests.yml
    │   ├── dependabot.yml
    │   └── pull_request_template.md
    ├── api/
    │   └── index.py
    ├── app/
    │   ├── static/
    │   │   ├── css/
    │   │   │   └── style.css
    │   │   └── js/
    │   │       └── script.js
    │   ├── templates/
    │   │   └── index.html
    │   ├── __init__.py
    │   ├── __main__.py
    │   ├── app.py
    │   └── routes.py
    ├── docs/
    │   ├── API_DOCUMENTATION.md
    │   ├── CHANGES.md
    │   ├── Conclusion.md
    │   ├── DEPLOYMENT_GUIDE.md
    │   ├── FINAL_RESULTS.md
    │   ├── FULL_AUDIT_REPORT.md
    │   ├── GITHUB_SETUP.md
    │   ├── Model_Assumptions.md
    │   ├── Project_Overview.md
    │   ├── STATISTICAL_METHODOLOGY.md
    │   ├── TEAM_CONTRIBUTIONS.md
    │   ├── Testing_Report.md
    │   └── USER_GUIDE.md
    ├── public/
    │   └── static/
    │       ├── css/
    │       │   └── style.css
    │       └── js/
    │           └── script.js
    ├── results/
    │   ├── comparison_summary.json
    │   └── scenario_results.csv
    ├── scripts/
    │   └── publish_github.ps1
    ├── simulation/
    │   ├── __init__.py
    │   ├── arrival_model.py
    │   ├── config.py
    │   ├── event_calendar.py
    │   ├── experiment_runner.py
    │   ├── metrics.py
    │   ├── pump_manager.py
    │   ├── queue_manager.py
    │   ├── results_analysis.py
    │   ├── service_model.py
    │   └── simulation_engine.py
    ├── tests/
    │   ├── test_arrival.py
    │   ├── test_config.py
    │   ├── test_event_calendar.py
    │   ├── test_flask_app.py
    │   ├── test_queue.py
    │   ├── test_service.py
    │   └── test_simulation.py
    ├── .gitignore
    ├── CONTRIBUTING.md
    ├── README.md
    ├── SECURITY.md
    ├── requirements.txt
    └── vercel.json
```

**Note:** This is a high-level repository structure. Some folders contain additional files and modules. Refer to the actual repository for the complete file listing.

# 12. Installation and Setup

This section explains how to download and configure the project on Windows, macOS, and Linux.

## 12.1 Prerequisites

Install the following tools:

| Requirement | Purpose |
|---|---|
| Python 3.x | Run the backend and simulation |
| Git | Clone the repository |
| pip | Install Python dependencies |
| Node.js | Optional JavaScript validation |

Verify the installation:

```bash
python --version
git --version
```

On macOS or Linux, you may need:

```bash
python3 --version
git --version
```

## 12.2 Clone the Repository

Run the following command:

```bash
git clone https://github.com/romanymagedshokry/Gas-Station-Queue-Optimization.git
```

Navigate to the project directory:

```bash
cd Gas-Station-Queue-Optimization
```

## 12.3 Create a Virtual Environment

**Windows:**

```powershell
py -m venv .venv
```

**macOS / Linux:**

```bash
python3 -m venv .venv
```

## 12.4 Activate the Virtual Environment

**Windows — PowerShell:**

```powershell
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks script execution:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Then activate the environment again.

**Windows — Command Prompt:**

```cmd
.venv\Scripts\activate.bat
```

**macOS:**

```bash
source .venv/bin/activate
```

**Linux:**

```bash
source .venv/bin/activate
```

After activation, the terminal should display:

```text
(.venv)
```

## 12.5 Install Dependencies

With the virtual environment activated:

**Windows:**

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

**macOS / Linux:**

```bash
python3 -m pip install --upgrade pip
python3 -m pip install -r requirements.txt
```

## 12.6 Run the Application

Start the Flask application:

**Windows:**

```powershell
python -m app
```

**macOS / Linux:**

```bash
python3 -m app
```

Open the application in your browser:

```text
http://127.0.0.1:5000/
```

## 12.7 Verify the Application

Open the health endpoint:

```text
http://127.0.0.1:5000/api/health
```

The endpoint should return a successful health response.

## 12.8 Stop the Application

Press:

```text
CTRL + C
```

To deactivate the virtual environment:

```bash
deactivate
```

# 13. Testing and Validation

The current repository source contains 39 test functions across simulation, configuration, queue, service, event-calendar, and Flask API components. See `docs/Testing_Report.md` for the inventory and the distinction between historical execution evidence and checks still pending.

## 13.1 Run Python Tests

**Windows:**

```powershell
python -m pytest -v
```

**macOS / Linux:**

```bash
python3 -m pytest -v
```

**Verification status:** earlier archive notes recorded 19 simulation/unit tests passing, while six Flask API tests were blocked because Flask was absent from that environment. The current repository source has since grown to 39 test functions; see `docs/Testing_Report.md` for the current inventory and checks that still require a fresh run. Install `requirements.txt` and run `python -m pytest -v` before claiming the complete suite passes.

## 13.2 JavaScript Syntax Validation

Make sure Node.js is installed.

Run:

```bash
node --check app/static/js/script.js
```

## 13.3 Validation Checklist

- [ ] Application starts successfully.
- [ ] Health endpoint responds correctly.
- [ ] Vehicle arrivals are generated.
- [ ] Service times follow the configured distribution.
- [ ] FCFS queue behavior is correct.
- [ ] Pumps are allocated correctly.
- [ ] All pump configurations are evaluated.
- [ ] Experiment results are generated.
- [ ] Performance metrics are calculated.
- [ ] Frontend results match backend results.

# 14. Deployment

The project includes deployment configuration for Vercel.

Production application:

https://gas-station-queue-optimization-flas.vercel.app/

For deployment configuration and verification, refer to:

`docs/DEPLOYMENT_GUIDE.md`

# 15. Team Organization

The project follows a 10-member team structure.

Each member is responsible for an independent component with a defined deliverable.

| Member | Role | Main Responsibility |
|---|---|---|
| S1 | Team Leader & Project Management | Project coordination and integration |
| S2 | Simulation Engine & Discrete-Event Logic | Event calendar and simulation engine |
| S3 | Arrival Process | Poisson and Exponential models |
| S4 | Service-Time Model | Triangular distribution |
| S5 | FCFS Queue & Pump Allocation | Queue and pump management |
| S6 | Scenario & Replication Manager | Experiment execution |
| S7 | Performance Metrics & Analysis | Metrics and results analysis |
| S8 | Flask Backend & API | Backend and API integration |
| S9 | Frontend Development | HTML, CSS, and JavaScript |
| S10 | Documentation, Testing & User Guide | Testing and project documentation |

For detailed responsibilities, see:

`docs/TEAM_CONTRIBUTIONS.md`

# 16. Development Timeline

The proposed implementation plan covers seven days.

| Day | Main Phase | Expected Deliverable |
|---|---|---|
| Day 1 | Requirements and Project Setup | Repository and agreed interfaces |
| Day 2 | Probability Models | Arrival, service, and queue components |
| Day 3 | Simulation Engine | Initial end-to-end simulation |
| Day 4 | Experiments and Metrics | Results for 1–8 pumps |
| Day 5 | Flask and Frontend | Working web application |
| Day 6 | Integration and Testing | Integrated and tested application |
| Day 7 | Final Preparation | Presentation and final review |

# 17. Documentation

Additional project documentation is available in the `docs/` directory.

| Document | Description |
|---|---|
| Project Overview | Project scope and objectives |
| Model Assumptions | Simulation assumptions |
| Statistical Methodology | Metrics and statistical calculations |
| Final Results | Experimental findings |
| API Documentation | Backend API information |
| S8 Flask Backend | S8 implementation, endpoints, validation, curl examples, and API testing |

Sample API payloads are available in `examples/api_request.json` and `examples/api_response.json`.
| User Guide | Application instructions (`docs/User_Guide.md`) |
| Testing Report | Testing and validation |
| Deployment Guide | Deployment instructions |
| Team Contributions | Team responsibilities |

# 18. Project Limitations

The simulation represents a simplified gas station environment.

The results depend on the selected assumptions and probability distributions.

The model does not automatically represent every real-world factor, such as:

- Different vehicle categories.
- Different fueling requirements.
- Real-time traffic conditions.
- Actual fuel station operating data.
- Unexpected pump failures.

These factors can be considered in future improvements.

# 19. Conclusion

The Gas Station Queue Optimization Simulator demonstrates how Discrete-Event Simulation can support operational decision-making.

By modeling vehicle arrivals, service times, queues, and pump availability, the system compares different capacity configurations and evaluates their performance.

The project provides a structured approach to:

- Understanding queue behavior.
- Measuring customer waiting times.
- Evaluating resource utilization.
- Comparing alternative configurations.
- Supporting pump-capacity decisions.

---

<div align="center">

**GAS STATION QUEUE OPTIMIZATION SIMULATOR**

*Modeling • Simulation • Analysis • Optimization*

</div>

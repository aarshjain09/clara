# Clara AI – Automated Retell Agent Generation Pipeline

## Overview

This project builds an automated system that converts **call transcripts into AI phone agent configurations** and updates them automatically when **new onboarding information is available**.

The pipeline works with two kinds of transcripts:

1. **Demo Calls** – conversations where companies explain their services, operations, and requirements.
2. **Onboarding Calls** – follow-up calls where additional configuration details or updates are provided.

From these transcripts, the system automatically:

- extracts structured business information
- creates a Retell-style AI phone agent configuration
- maintains versioned configurations
- tracks changes between versions
- visualizes the results through a dashboard

The entire system runs locally using **free tools**, ensuring the assignment requirement of **zero-cost implementation** is met.

---

# System Architecture

The system is organized into five primary components:

1. **Transcript Dataset**
2. **Automation Workflow (n8n)**
3. **Python Processing Pipeline**
4. **Local API Server**
5. **Visualization Dashboard**

### High-Level Workflow

```
Demo Transcript
↓
n8n Workflow
↓
Python API Trigger
↓
Information Extraction
↓
Account Memo JSON
↓
Agent Configuration (v1)
↓
Stored Output
```

When onboarding updates arrive:

```
Onboarding Transcript
↓
n8n Workflow
↓
Update Engine
↓
Agent Configuration (v2)
↓
Changelog + Dashboard Diff Viewer
```

---

# Key Features

## Automated Workflow

The entire process is orchestrated using **n8n automation**.

A single workflow performs:

1. Demo pipeline → generates agent configuration **v1**
2. Onboarding pipeline → generates updated configuration **v2**

---

## Structured Data Extraction

Demo transcripts are converted into structured **Account Memo JSON**, including details such as:

- company name  
- services offered  
- office address  
- business hours  
- emergency definitions  
- call routing rules  

---

## AI Agent Configuration Generation

Using the extracted information, the system automatically generates a **Retell-style agent configuration** containing:

- system prompt
- conversation flow
- emergency handling rules
- call transfer procedures
- fallback responses

---

## Versioned Agent Updates

Agent configurations are stored with version control.

```
v1 → generated from demo call
v2 → updated after onboarding call
```

Each version is saved independently.

---

## Change Tracking

Whenever the onboarding call modifies configuration data, the system generates a **changelog** highlighting the differences.

Example:

```
Version v1 → v2

Added emergency trigger: gas leak
Updated business hours to 24/7
```

---

## Dashboard Visualization

A **Streamlit dashboard** provides a simple interface for viewing system outputs.

The dashboard displays:

- processed accounts
- agent configuration v1
- agent configuration v2
- detected differences between versions

---

# Project Structure

```
clara-ai-assignment/

dataset/
   demo_calls/
   onboarding_calls/

scripts/
   extractor.py
   agent_generator.py
   updater.py
   diff_generator.py
   batch_runner.py
   onboarding_runner.py
   api_server.py
   utils.py

workflows/
   unified_pipeline.json

outputs/
   accounts/

changelog/

dashboard.py
README.md
docker-compose.yml
requirements.txt
```

---

# Dataset

The dataset contains transcripts that act as inputs for the pipeline.

```
dataset/
   demo_calls/
      account_001.txt
      account_002.txt
      account_003.txt
      account_004.txt
      account_005.txt

   onboarding_calls/
      account_001.txt
      account_002.txt
      account_003.txt
      account_004.txt
      account_005.txt
```

Each transcript represents a specific customer account.

---

# Outputs

Generated outputs are stored in:

```
outputs/accounts/
```

Example structure:

```
account_001/

v1/
   memo.json
   agent_spec.json

v2/
   memo.json
   agent_spec.json
```

Changelog files are stored in:

```
changelog/
account_001.md
```

---

# Running the System

## 1. Install Dependencies

```
pip install flask streamlit
```

---

## 2. Start the Python API Server

The API allows **n8n to trigger the processing pipeline**.

```
python scripts/api_server.py
```

Server URL:

```
http://localhost:5000
```

Available endpoints:

```
/run-demo
/run-onboarding
```

---

## 3. Start n8n

Run n8n using Docker:

```
docker compose up
```

Open the interface at:

```
http://localhost:5678
```

Import the workflow file:

```
workflows/unified_pipeline.json
```

---

## 4. Execute the Automation Pipeline

Run the workflow inside n8n.

The system will automatically:

1. Process demo transcripts
2. Generate agent configurations (v1)
3. Process onboarding transcripts
4. Update configurations (v2)
5. Generate changelogs

---

# Dashboard

To view generated agents and version differences:

```
streamlit run dashboard.py
```

Open in browser:

```
http://localhost:8501
```

The dashboard displays:

- processed accounts
- v1 vs v2 agent configuration
- configuration differences

---

# Design Decisions

## Rule-Based Extraction

To maintain the **zero-cost constraint**, the system uses **rule-based extraction** instead of paid LLM APIs.

---

## JSON-Based Storage

All generated artifacts are stored in JSON format to ensure:

- transparency
- reproducibility
- easy version control

---

## API-Driven Automation

The Python pipeline is triggered through a local API so that **n8n can orchestrate the workflow without executing system commands directly**.

---

# Known Limitations

- Extraction rules are basic and may miss complex transcript structures.
- Retell integration is simulated using configuration JSON files.
- The system assumes transcripts are already available.

---

# Future Improvements

Possible enhancements include:

- LLM-based information extraction
- direct Retell API integration
- database-backed storage
- automated transcript ingestion
- enhanced monitoring dashboard

---

# Demo Video

A Loom demo showcases:

- running the automation workflow
- generated outputs
- agent version updates
- dashboard visualization

---

# Summary

This project demonstrates an automated pipeline that converts **call transcripts into AI phone agent configurations** and updates those agents whenever onboarding information changes.

Core capabilities include:

- automation orchestration
- structured data extraction
- agent configuration generation
- version management
- change tracking
- dashboard visualization

Overall, the system acts as a **mini AI operations pipeline for managing customer-specific AI agents**.

# FNOL Agent – Intelligent Document Processing System

## Overview

**FNOL Agent** is an AI-powered **First Notice of Loss (FNOL)** document processing system designed to automate insurance claim intake. It extracts key claim information, identifies missing or inconsistent data, flags potential fraud indicators, and routes claims to the appropriate processing workflow.

The solution helps **insurance companies, claim processors, and loss adjusters** reduce manual effort, improve accuracy, and speed up initial claim decisions. It integrates with **Microsoft Azure Foundry API** for scalable cloud-based document processing.

---

## Key Features

### Intelligent Document Processing

* Automatic extraction of policy, incident, claimant, asset, and claim details
* Supports TXT, PDF, DOC, and DOCX formats
* Auto-detects and handles multiple file encodings
* Provides extraction confidence scores

### Smart Claim Routing

* Detects missing mandatory fields and inconsistencies
* Identifies potential fraud indicators
* Routes claims to:

  * **Fast-Track Processing**
  * **Standard Processing**
  * **Manual Review**
  * **Fraud Investigation**
* Rule-based decision engine with clear routing explanations

### Web & API Access

* Web-based UI for single and batch document uploads
* Real-time processing results
* Export results in JSON or CSV
* REST APIs for external system integration

### Azure Integration

* Microsoft Azure Foundry API support
* Secure environment-based configuration
* API health check and status monitoring

---

## High-Level Architecture

```
fnol-agent/
├── app.py              # Flask web app & REST APIs
├── src/
│   ├── extractor.py    # FNOL field extraction logic
│   ├── router.py       # Claim routing engine
│   ├── agent.py        # CLI orchestration
│   └── azure_foundry.py# Azure Foundry integration
├── documents/          # Sample FNOL files
├── uploads/            # Uploaded documents
├── output/             # Processing results
├── templates/          # Web UI
└── static/             # UI assets
```

---

## Installation & Setup (Quick)

### Prerequisites

* Python 3.7+
* pip
* Windows / macOS / Linux

### Run Application

```bash
pip install -r requirements.txt
python start_app.py
```

Access UI: **[http://localhost:5000](http://localhost:5000)**

(Optional) Configure Azure in `.env`:

```env
AZURE_API_KEY=REDACTED
AZURE_ENDPOINT=<your-endpoint>
```

---

## Usage

### Web Interface

* Upload single or multiple FNOL documents
* View:

  * Extracted fields
  * Missing information
  * Risk flags
  * Recommended processing route
  * Routing explanation
* Export results as JSON or CSV

### Command Line

```bash
python -m src.agent
```

Processes sample FNOL documents and saves output to `/output`.

---

## Routing Logic Summary

| Route               | When Used                           |
| ------------------- | ----------------------------------- |
| Fast-Track          | Complete info, low risk             |
| Standard            | Moderate damage, no red flags       |
| Manual Review       | Missing or ambiguous data           |
| Fraud Investigation | Inconsistencies or fraud indicators |

---

## Output Example (Simplified)

```json
{
  "documentFile": "fnol_001.txt",
  "extractedFields": { ... },
  "missingFields": ["damagePhotos"],
  "flags": ["collision_claim"],
  "recommendedRoute": "Standard Processing",
  "extractionConfidence": 0.92
}
```

---

## Security & Reliability

* Secure API key handling via environment variables
* File size and format validation
* Input sanitization and pattern validation
* Ready for production hardening (HTTPS, authentication, logging)

---

## Performance

* Single document processing: ~100 ms
* Batch processing supported
* Lightweight and scalable design

---

## Tech Stack

* **Backend**: Python, Flask
* **AI/Processing**: Regex + NLP patterns
* **Cloud**: Microsoft Azure Foundry API
* **Frontend**: HTML, CSS, JavaScript

---

## Project Status

* **Version**: 1.0.0
* **Status**: Production-ready
* **Repository**: [https://github.com/LEPAKSHI123456/synapx](https://github.com/LEPAKSHI123456/synapx)

# AI_ML_Project Setup Guide

This document contains the complete setup process for running the AI_ML_Project locally with Google BigQuery integration.

---

## 1. Install Homebrew (If Not Installed)

```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

Verify installation:

```bash
brew --version
```

---

## 2. Install Python 3.11 (Recommended Stable Version)

```bash
brew install python@3.11
```

Verify:

```bash
/opt/homebrew/bin/python3.11 --version
```

---

## 3. Create Project Folder

```bash
mkdir AI_ML_Project
cd AI_ML_Project
```

---

## 4. Create Virtual Environment

```bash
/opt/homebrew/bin/python3.11 -m venv myenv
```

Activate environment:

```bash
source myenv/bin/activate
```

Verify activation:

```bash
which python
```

It should point inside `myenv`.

---

## 5. Install Required Python Packages

Create `requirements.txt`:

```
google-cloud-bigquery
google-auth
pandas
pyarrow
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## 6. Install Google Cloud CLI (Manual Installation)

Install using curl:

```bash
curl https://sdk.cloud.google.com | bash
```

Follow prompts:

* Accept default installation directory
* Allow it to update your shell profile

Restart terminal after installation.

Verify installation:

```bash
gcloud --version
```

---

## 7. Authenticate with Google Cloud

### CLI Authentication

```bash
gcloud auth login
```

### Application Default Credentials (For Python SDK)

```bash
gcloud auth application-default login
```

---

## 8. Create New Google Cloud Project

```bash
gcloud projects create ai-ml-project-arpit --name="AI ML Project"
```

Set project as active:

```bash
gcloud config set project ai-ml-project-arpit
```

---

## 9. Enable BigQuery API

```bash
gcloud services enable bigquery.googleapis.com
```

---

## 10. Set Quota Project for ADC

```bash
gcloud auth application-default set-quota-project ai-ml-project-arpit
```

---

## 11. Verify Configuration

Check active project:

```bash
gcloud config list
```

Ensure correct project is displayed.

---

## 12. Test BigQuery Connection

Create file `check_dataset.py`:

```python
from google.cloud import bigquery

client = bigquery.Client()
dataset_id = "bigquery-public-data.stackoverflow"

dataset = client.get_dataset(dataset_id)
print(f"Dataset loaded: {dataset.dataset_id}")

tables = client.list_tables(dataset_id)

for table in tables:
    print(table.table_id)
```

Run:

```bash
python check_dataset.py
```

If setup is correct, it will list all StackOverflow dataset tables.

---

## 13. Deactivate Virtual Environment

When done:

```bash
deactivate
```

---

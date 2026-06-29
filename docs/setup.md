# Installation & Setup Guide

This guide walks you through setting up your local environment to run the **AI-PURPOSE** engine and its core machine learning pipelines.

---

## 🛠️ Step-by-Step Installation

Follow these steps in sequence to provision your environment and resolve system dependencies cleanly.

### Step 1: Environment Isolation
Isolate your project dependencies by creating a localized virtual environment in the repository root directory. This prevents version conflicts with other Python projects on your machine.

```bash
# Create a virtual environment named 'venv'
python3 -m venv venv

# Activate the virtual environment
# On macOS and Linux:
source venv/bin/activate

# On Windows (Command Prompt):
# venv\Scripts\activate.bat

# On Windows (PowerShell):
# .\venv\Scripts\Activate.ps1
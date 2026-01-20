# Quickstart Guide: Quantum Computing Demo

**Phase 1 Output** | **Date**: 2026-01-20 | **Branch**: `001-quantum-demo`

Get from zero to running your first quantum circuit in under 30 minutes! 🚀

---

## Table of Contents

1. [Prerequisites](#1-prerequisites)
2. [Install uv Package Manager](#2-install-uv-package-manager)
3. [Clone and Set Up the Project](#3-clone-and-set-up-the-project)
4. [Run Your First Simulation (No Account Needed)](#4-run-your-first-simulation-no-account-needed)
5. [Create IBM Quantum Account (Free)](#5-create-ibm-quantum-account-free)
6. [Run on Real Quantum Hardware](#6-run-on-real-quantum-hardware)
7. [Troubleshooting](#7-troubleshooting)

---

## 1. Prerequisites

Before starting, ensure you have:

| Requirement | Check Command | Expected Output |
|-------------|---------------|-----------------|
| Python 3.10+ | `python --version` | `Python 3.10.x` or higher |
| Internet access | Open a browser | Can access websites |

### Don't have Python?

**Windows**: Download from [python.org](https://www.python.org/downloads/) and check "Add Python to PATH" during installation.

**macOS**: 
```bash
brew install python@3.11
```

**Linux**:
```bash
sudo apt update && sudo apt install python3.11 python3.11-venv
```

---

## 2. Install uv Package Manager

`uv` is a fast Python package manager (10-100x faster than pip).

### Windows (PowerShell)

```powershell
# Option 1: Using pip
pip install uv

# Option 2: Using installer script
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
```

### macOS / Linux

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### Verify Installation

```bash
uv --version
# Expected: uv 0.x.x
```

---

## 3. Clone and Set Up the Project

### Step 3.1: Clone the Repository

```bash
git clone https://github.com/AffDk/quantum_try.git
cd quantum_try
```

### Step 3.2: Create Virtual Environment

```bash
uv venv
```

### Step 3.3: Activate Virtual Environment

**Windows PowerShell**:
```powershell
.venv\Scripts\Activate.ps1
```

**Windows Command Prompt**:
```cmd
.venv\Scripts\activate
```

**macOS / Linux**:
```bash
source .venv/bin/activate
```

You should see `(.venv)` at the start of your prompt.

### Step 3.4: Install Dependencies

```bash
uv pip install -e ".[dev]"
```

This installs:
- `qiskit` — Quantum computing SDK
- `qiskit-ibm-runtime` — IBM Quantum hardware access
- `matplotlib` — Visualization
- `numpy` — Numerical operations
- `pytest` — Testing

**⏱️ Time**: About 1-2 minutes

---

## 4. Run Your First Simulation (No Account Needed)

Let's run a quantum circuit on your local computer!

### Step 4.1: Run the Superposition Example

```bash
python quantum_demo/examples/01_superposition.py
```

### Expected Output

```
🔷 Quantum Superposition Demo
═══════════════════════════════

Creating a qubit and putting it in superposition...

Circuit:
     ┌───┐┌─┐
q_0: ┤ H ├┤M├
     └───┘└╥┘
c: 1/══════╩═
           0

Running on local simulator (1000 shots)...

Results:
  |0⟩: 498 (49.8%)
  |1⟩: 502 (50.2%)

✅ This demonstrates superposition!
   The qubit was in BOTH states simultaneously.
   Measurement collapsed it to |0⟩ or |1⟩ with equal probability.
```

A histogram window will also open showing the results.

### Step 4.2: Run the Entanglement Example

```bash
python quantum_demo/examples/02_entanglement.py
```

You'll see correlated measurements — both qubits always match!

---

## 5. Create IBM Quantum Account (Free)

To run on **real quantum hardware**, you need a free IBM Quantum account.

### Step 5.1: Create Account

1. Go to [https://quantum.cloud.ibm.com/](https://quantum.cloud.ibm.com/)
2. Click **"Create an IBMid account"** or sign in with Google
3. Fill in your details and verify your email
4. Log in to the IBM Quantum Platform

**⏱️ Time**: About 5 minutes

### Step 5.2: Get Your API Token

1. Once logged in, click your **profile icon** (top right)
2. Click **"Manage account"**
3. Scroll to **"API token"** section
4. Click **"Regenerate"** (or copy if already generated)
5. **Copy the token** — you'll need it in the next step

⚠️ **Keep your token secret!** Don't share it or commit it to git.

### Step 5.3: Save Your Token

**Option A: Environment Variable (Recommended)**

**Windows PowerShell**:
```powershell
$env:IBM_QUANTUM_TOKEN = "paste-your-token-here"
```

**Windows Command Prompt**:
```cmd
set IBM_QUANTUM_TOKEN=paste-your-token-here
```

**macOS / Linux**:
```bash
export IBM_QUANTUM_TOKEN="paste-your-token-here"
```

**Option B: Save Permanently** (one-time setup)

```bash
python -c "from qiskit_ibm_runtime import QiskitRuntimeService; QiskitRuntimeService.save_account(channel='ibm_quantum_platform', token='paste-your-token-here')"
```

This saves your token to `~/.qiskit/qiskit-ibm.json`.

---

## 6. Run on Real Quantum Hardware

Now for the exciting part — running on an actual quantum computer!

### Step 6.1: Run Hello Quantum

```bash
python quantum_demo/examples/03_hello_quantum.py
```

### Expected Output

```
🔷 Hello Quantum! - Running on Real Hardware
═══════════════════════════════════════════════

Connecting to IBM Quantum...
✅ Connected!

Available quantum computers:
  - ibm_brisbane (127 qubits) - Queue: 12 jobs
  - ibm_kyiv (127 qubits) - Queue: 5 jobs
  - ibm_sherbrooke (127 qubits) - Queue: 8 jobs

Selecting least busy backend...
🎯 Using: ibm_kyiv

Submitting job...
📤 Job submitted: job_id=abc123xyz

Waiting for results (this may take a few minutes)...
⏳ Queue position: 3
⏳ Queue position: 2
⏳ Queue position: 1
🔄 Running...

✅ Job completed!

Results from REAL quantum hardware:
  |0⟩: 489 (48.9%)
  |1⟩: 511 (51.1%)

🎉 Congratulations! You just ran code on a real quantum computer!
```

### Understanding the Results

- **~50/50 split** — The qubit was in superposition, so measurement gives |0⟩ or |1⟩ with equal probability
- **Not exactly 50/50** — Real quantum computers have noise and errors, which is normal!
- **Queue time** — Free tier users share the hardware, so there's typically a 1-5 minute wait

---

## 7. Troubleshooting

### "No module named 'qiskit'"

Your virtual environment isn't activated. Run:

```bash
# Windows PowerShell
.venv\Scripts\Activate.ps1

# macOS/Linux
source .venv/bin/activate
```

### "IBMNotAuthorizedError: Invalid token"

Your API token is invalid or expired:

1. Go to [IBM Quantum Platform](https://quantum.cloud.ibm.com/)
2. Regenerate your API token
3. Update your environment variable or saved credentials

### "Connection refused" or timeout

You don't have internet access. Use the local simulator instead:

```bash
python quantum_demo/examples/01_superposition.py
```

### "No backends available"

All IBM Quantum computers are busy. Try:
- Wait a few minutes and try again
- Use the local simulator for now

### Long queue times

Free tier users share access. If the queue is long:
- Your job will still run — just wait!
- Try running during off-peak hours (early morning US time)
- Use the simulator for quick experiments

---

## Next Steps

After completing this quickstart:

1. **Read the inline comments** in each example script — they explain the quantum concepts
2. **Modify the examples** — Try adding more qubits or different gates
3. **Read the glossary** in `docs/glossary.md` for quantum terminology
4. **Explore IBM Quantum Learning** — [Free courses and tutorials](https://learning.quantum.ibm.com/)

---

## Quick Reference

| Command | Purpose |
|---------|---------|
| `uv venv` | Create virtual environment |
| `.venv\Scripts\Activate.ps1` | Activate venv (Windows) |
| `source .venv/bin/activate` | Activate venv (macOS/Linux) |
| `uv pip install -e ".[dev]"` | Install dependencies |
| `python quantum_demo/examples/01_superposition.py` | Run superposition demo |
| `python quantum_demo/examples/02_entanglement.py` | Run entanglement demo |
| `python quantum_demo/examples/03_hello_quantum.py` | Run on real hardware |
| `pytest` | Run all tests |

---

**Questions?** Open an issue on GitHub or check the [IBM Quantum documentation](https://quantum.cloud.ibm.com/docs/).

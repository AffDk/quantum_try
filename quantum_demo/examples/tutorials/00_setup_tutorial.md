# 🛠️ Environment Setup Tutorial

> **Verifying your quantum computing development environment**

This tutorial explains the `00_setup_environment.py` example, which checks that all prerequisites are correctly installed.

---

## What Are We Testing?

This example verifies that:

1. **Python** is installed (version 3.10+)
2. **Qiskit** core packages are available
3. **Local simulator** works correctly
4. **IBM Quantum credentials** are configured (optional)

---

## The Verification Flow

```mermaid
flowchart TD
    subgraph Required["Required Components"]
        A["Python 3.10+"]
        B["Qiskit Core"]
        C["Qiskit Aer"]
        D["qiskit-ibm-runtime"]
        E["NumPy"]
        F["Matplotlib"]
    end
    
    subgraph Tests["Functionality Tests"]
        G["Simulator Execution"]
    end
    
    subgraph Optional["Optional Components"]
        H["IBM Quantum Credentials"]
    end
    
    Required --> Tests --> Optional
    
    Tests --> |"All Pass"| Success["✓ Ready!"]
    Tests --> |"Any Fail"| Fail["✗ Fix Issues"]
```

---

## Package Dependencies

```mermaid
flowchart TB
    subgraph Core["Qiskit Core"]
        Q["qiskit >= 1.0.0"]
    end
    
    subgraph Simulation["Local Simulation"]
        A["qiskit-aer >= 0.14.0"]
    end
    
    subgraph Cloud["IBM Cloud Access"]
        R["qiskit-ibm-runtime >= 0.20.0"]
    end
    
    subgraph Viz["Visualization"]
        M["matplotlib >= 3.7.0"]
        N["numpy >= 1.24.0"]
    end
    
    Q --> A
    Q --> R
    A --> N
    M --> N
```

---

## What Each Package Does

| Package | Purpose | Required For |
|---------|---------|--------------|
| `qiskit` | Core circuit building | All examples |
| `qiskit-aer` | Local simulator | Examples 01, 02 |
| `qiskit-ibm-runtime` | IBM cloud access | Example 03 |
| `numpy` | Numerical operations | All examples |
| `matplotlib` | Result visualization | All examples |

---

## Installation Steps

```mermaid
flowchart LR
    subgraph Step1["1. Create Environment"]
        A["uv venv"]
    end
    
    subgraph Step2["2. Activate"]
        B["Activate.ps1"]
    end
    
    subgraph Step3["3. Install"]
        C["uv pip install -e '.[dev]'"]
    end
    
    subgraph Step4["4. Verify"]
        D["python 00_setup_environment.py"]
    end
    
    Step1 --> Step2 --> Step3 --> Step4
```

### Commands

```bash
# Windows PowerShell
uv venv
.venv\Scripts\Activate.ps1
uv pip install -e ".[dev]"

# macOS/Linux
uv venv
source .venv/bin/activate
uv pip install -e ".[dev]"
```

---

## Check Results Explained

### ✓ PASS Indicators

```mermaid
flowchart LR
    subgraph Pass["What PASS means"]
        P1["✓ Python Version"] --> P1E["Python 3.10+ detected"]
        P2["✓ Qiskit Core"] --> P2E["qiskit package importable"]
        P3["✓ Simulator"] --> P3E["Can run quantum circuits"]
        P4["✓ Credentials"] --> P4E["IBM Quantum connected"]
    end
```

### ✗ FAIL Indicators

```mermaid
flowchart LR
    subgraph Fail["What FAIL means"]
        F1["✗ Package not found"] --> F1S["Run: uv pip install ..."]
        F2["✗ Wrong version"] --> F2S["Update the package"]
        F3["✗ Simulator failed"] --> F3S["Reinstall qiskit-aer"]
        F4["✗ Credentials"] --> F4S["Set IBM_QUANTUM_TOKEN"]
    end
```

---

## Troubleshooting Guide

```mermaid
flowchart TD
    Start["Check failed?"] --> Q1{"Which component?"}
    
    Q1 --> |Python| P["Update Python to 3.10+"]
    Q1 --> |Qiskit| Q["uv pip install qiskit"]
    Q1 --> |Aer| A["uv pip install qiskit-aer"]
    Q1 --> |Runtime| R["uv pip install qiskit-ibm-runtime"]
    Q1 --> |NumPy| N["uv pip install numpy"]
    Q1 --> |Matplotlib| M["uv pip install matplotlib"]
    Q1 --> |Credentials| C["Set IBM_QUANTUM_TOKEN"]
    
    P --> Retry["Run check again"]
    Q --> Retry
    A --> Retry
    R --> Retry
    N --> Retry
    M --> Retry
    C --> Retry
```

### Common Issues

| Issue | Symptom | Solution |
|-------|---------|----------|
| Environment not activated | All packages missing | Run `Activate.ps1` |
| Old packages | Version mismatch | Run `uv pip install -e ".[dev]"` |
| No credentials | IBM check fails | Set `$env:IBM_QUANTUM_TOKEN` |
| Firewall blocking | Connection timeout | Check network settings |

---

## Environment Variable Setup

### For IBM Quantum (Optional)

```mermaid
flowchart LR
    subgraph Get["Get Token"]
        A["Login to quantum.ibm.com"]
        B["Go to Account Settings"]
        C["Copy API Token"]
    end
    
    subgraph Set["Set Token"]
        D["PowerShell: $env:IBM_QUANTUM_TOKEN = 'token'"]
        E["Bash: export IBM_QUANTUM_TOKEN='token'"]
    end
    
    Get --> Set
```

### PowerShell Commands

```powershell
# Set for current session
$env:IBM_QUANTUM_TOKEN = "your-token-here"

# Verify it's set
$env:IBM_QUANTUM_TOKEN

# Should show your token (or first few characters)
```

---

## Running the Check

```bash
# Make sure environment is activated first!
.venv\Scripts\Activate.ps1  # Windows
source .venv/bin/activate    # macOS/Linux

# Run the setup check
python quantum_demo/examples/00_setup_environment.py
```

### Expected Output (All Passing)

```
============================================================
  QUANTUM DEMO - ENVIRONMENT CHECK
============================================================

REQUIRED COMPONENTS:
----------------------------------------
  ✓ [PASS] Python Version
           Python 3.12.10
  ✓ [PASS] Qiskit Core
           Qiskit 2.3.0
  ✓ [PASS] Qiskit Aer (Simulator)
           AerSimulator available (aer_simulator)
  ✓ [PASS] Qiskit IBM Runtime
           qiskit-ibm-runtime available
  ✓ [PASS] NumPy
           numpy 2.4.1
  ✓ [PASS] Matplotlib
           matplotlib 3.10.8

FUNCTIONALITY TESTS:
----------------------------------------
  ✓ [PASS] Simulator Execution
           Simulator test passed (got {'0': 498, '1': 502})

OPTIONAL COMPONENTS:
----------------------------------------
  ✓ [PASS] IBM Quantum Credentials
           IBM Quantum connected (3 backends)

============================================================
  ✓ ALL REQUIRED CHECKS PASSED!

  You're ready to run the quantum demos:
    python quantum_demo/examples/01_superposition.py
    python quantum_demo/examples/02_entanglement.py
============================================================
```

---

## What the Simulator Test Does

```mermaid
sequenceDiagram
    participant Test as Setup Check
    participant Sim as AerSimulator
    participant Circuit as Test Circuit
    
    Test->>Circuit: Create H gate circuit
    Test->>Sim: Run with 10 shots
    Sim->>Circuit: Execute
    Circuit->>Sim: Results
    Sim->>Test: {'0': 5, '1': 5} (approximately)
    Test->>Test: Verify results make sense
    Note over Test: ✓ Simulator works!
```

The test creates a simple superposition circuit and runs it 10 times. If we get results (even if not exactly 50/50), the simulator is working.

---

## Key Takeaways

| Check | What It Verifies |
|-------|------------------|
| Python version | Compatible runtime |
| Qiskit packages | All dependencies installed |
| Simulator test | Can actually run circuits |
| IBM credentials | Ready for cloud access |

---

## After Setup

Once all checks pass, you're ready to:

1. ➡️ Learn superposition: [01_superposition_tutorial.md](01_superposition_tutorial.md)
2. ➡️ Learn entanglement: [02_entanglement_tutorial.md](02_entanglement_tutorial.md)
3. ➡️ Run on real hardware: [03_hello_quantum_tutorial.md](03_hello_quantum_tutorial.md)

---

**Your environment is ready for quantum computing! 🚀**

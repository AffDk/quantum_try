# Research: Quantum Computing Demo

**Phase 0 Output** | **Date**: 2026-01-20 | **Branch**: `001-quantum-demo`

## Research Tasks Completed

### 1. IBM Quantum Platform Setup (Free Tier)

**Decision**: Use IBM Quantum Platform with free Open Plan

**Rationale**:
- IBM Quantum offers free access to real quantum hardware through the Open Plan
- No credit card required for basic usage
- Provides access to 127+ qubit processors
- Well-documented Python SDK (Qiskit)
- Large community and learning resources

**Alternatives Considered**:
| Provider | Cost | Hardware Access | Why Not Selected |
|----------|------|-----------------|------------------|
| Amazon Braket | Pay-per-use ($0.30/task min) | Yes | Not free |
| Azure Quantum | Pay-per-use | Yes | Not free for beginners |
| Google Cirq | Free simulator only | No real hardware | No hardware access |
| IBM Quantum | Free (Open Plan) | Yes | ✅ Selected |

**Setup Process**:
1. Create IBM Cloud account at https://quantum.cloud.ibm.com/registration
2. Log in with IBMid or Google account
3. Create a service instance (Open Plan - free)
4. Copy API token from the dashboard
5. Save token as environment variable `IBM_QUANTUM_TOKEN`

---

### 2. Qiskit SDK Best Practices

**Decision**: Use Qiskit 1.x with qiskit-ibm-runtime

**Rationale**:
- Qiskit 1.x is the current stable release series
- `qiskit-ibm-runtime` is the recommended package for IBM hardware access
- Separates local simulation from cloud execution cleanly

**Package Requirements**:
```
qiskit>=1.0.0
qiskit-ibm-runtime>=0.20.0
matplotlib>=3.7.0
numpy>=1.24.0
```

**Key API Patterns**:

1. **Local Simulation** (no account needed):
```python
from qiskit import QuantumCircuit
from qiskit.primitives import StatevectorSampler

circuit = QuantumCircuit(1, 1)
circuit.h(0)  # Hadamard gate
circuit.measure(0, 0)

sampler = StatevectorSampler()
result = sampler.run([circuit]).result()
```

2. **IBM Hardware Execution** (requires account):
```python
from qiskit_ibm_runtime import QiskitRuntimeService, SamplerV2

service = QiskitRuntimeService()  # Uses saved credentials
backend = service.least_busy(operational=True, simulator=False)

sampler = SamplerV2(backend)
job = sampler.run([circuit])
result = job.result()
```

---

### 3. Environment Management with uv

**Decision**: Use `uv` for virtual environment and package management

**Rationale**:
- 10-100x faster than pip for dependency resolution
- Drop-in replacement for pip commands
- Creates isolated virtual environments
- Single tool for venv creation and package installation

**Setup Commands**:
```bash
# Install uv (if not already installed)
curl -LsSf https://astral.sh/uv/install.sh | sh  # macOS/Linux
# OR: pip install uv  # Windows

# Create virtual environment
uv venv

# Activate (Windows PowerShell)
.venv\Scripts\Activate.ps1

# Activate (macOS/Linux)
source .venv/bin/activate

# Install dependencies
uv pip install qiskit qiskit-ibm-runtime matplotlib numpy pytest
```

---

### 4. Credential Security

**Decision**: Store IBM Quantum API token as environment variable

**Rationale**:
- Never hardcode credentials in source code
- Environment variables work across all operating systems
- Easy to set up in development and CI/CD environments
- Qiskit supports automatic credential loading

**Implementation**:

1. **Set environment variable** (one-time setup):
   - Windows: `$env:IBM_QUANTUM_TOKEN = "your-token-here"`
   - macOS/Linux: `export IBM_QUANTUM_TOKEN="your-token-here"`

2. **Save credentials to disk** (optional, for convenience):
```python
from qiskit_ibm_runtime import QiskitRuntimeService
QiskitRuntimeService.save_account(channel="ibm_quantum_platform", token="your-token")
```

3. **Load credentials in code**:
```python
import os
from qiskit_ibm_runtime import QiskitRuntimeService

# Option 1: From environment variable
token = os.environ.get("IBM_QUANTUM_TOKEN")
service = QiskitRuntimeService(channel="ibm_quantum_platform", token=token)

# Option 2: From saved account (if save_account was used)
service = QiskitRuntimeService()
```

---

### 5. Visualization Patterns

**Decision**: Use matplotlib with qiskit's built-in visualization

**Rationale**:
- Qiskit provides `plot_histogram()` for measurement results
- matplotlib is widely known and well-documented
- Works in both scripts and Jupyter notebooks

**Implementation**:
```python
from qiskit.visualization import plot_histogram
import matplotlib.pyplot as plt

# After getting results
counts = result.get_counts()
plot_histogram(counts)
plt.title("Measurement Results")
plt.savefig("results.png")
plt.show()
```

---

### 6. Error Handling Strategy

**Decision**: Graceful degradation with informative messages

**Patterns Identified**:

| Error Scenario | Detection | Response |
|----------------|-----------|----------|
| No internet | `ConnectionError` | Fall back to simulator |
| Invalid token | `IBMNotAuthorizedError` | Print token refresh instructions |
| Queue timeout | Job status check | Show queue position, offer simulator |
| Hardware unavailable | `backend.status()` check | List available backends |

**Example**:
```python
try:
    service = QiskitRuntimeService()
    backend = service.least_busy(operational=True)
except Exception as e:
    print(f"⚠️  Cannot connect to IBM Quantum: {e}")
    print("Falling back to local simulator...")
    # Use StatevectorSampler instead
```

---

## Unknowns Resolved

| Original Unknown | Resolution |
|------------------|------------|
| Which quantum provider? | IBM Quantum (free Open Plan) |
| How to authenticate? | Environment variable + optional save_account() |
| Which Qiskit version? | Qiskit 1.x with qiskit-ibm-runtime |
| How to visualize? | matplotlib with plot_histogram() |
| Queue wait times? | Fall back to local simulator when long |

## Next Steps

Proceed to **Phase 1: Design & Contracts** to generate:
- `data-model.md` — Quantum entities (qubit states, gates, circuits)
- `contracts/` — API patterns for Qiskit usage
- `quickstart.md` — Getting started guide

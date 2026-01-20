# API Contracts: Qiskit Usage Patterns

**Phase 1 Output** | **Date**: 2026-01-20 | **Branch**: `001-quantum-demo`

This document defines the standard patterns for using Qiskit in the demo project.

---

## Contract 1: Circuit Creation

### Purpose
Create a quantum circuit with specified qubits and classical bits.

### Signature
```python
def create_circuit(num_qubits: int, num_classical_bits: int = None) -> QuantumCircuit
```

### Parameters
| Name | Type | Required | Default | Description |
|------|------|----------|---------|-------------|
| num_qubits | int | Yes | - | Number of quantum bits (≥1) |
| num_classical_bits | int | No | num_qubits | Number of classical bits for measurement |

### Returns
`QuantumCircuit` — Empty circuit ready for gates

### Example
```python
from qiskit import QuantumCircuit

# 1 qubit, 1 classical bit
circuit = QuantumCircuit(1, 1)

# 2 qubits, 2 classical bits (for entanglement)
circuit = QuantumCircuit(2, 2)
```

### Errors
| Error | Cause | Resolution |
|-------|-------|------------|
| `CircuitError` | num_qubits < 1 | Use at least 1 qubit |

---

## Contract 2: Apply Gates

### Purpose
Transform qubit states using quantum gates.

### Signatures
```python
circuit.h(qubit: int) -> None           # Hadamard
circuit.x(qubit: int) -> None           # Pauli-X (NOT)
circuit.z(qubit: int) -> None           # Pauli-Z (phase)
circuit.cx(control: int, target: int) -> None  # CNOT
```

### Parameters
| Name | Type | Constraint | Description |
|------|------|------------|-------------|
| qubit | int | 0 ≤ qubit < num_qubits | Target qubit index |
| control | int | control ≠ target | Control qubit for CNOT |
| target | int | target ≠ control | Target qubit for CNOT |

### Example
```python
# Superposition: put qubit 0 in |+⟩ state
circuit.h(0)

# Entanglement: create Bell state |Φ+⟩
circuit.h(0)      # Superposition on qubit 0
circuit.cx(0, 1)  # Entangle qubit 0 and 1
```

### Errors
| Error | Cause | Resolution |
|-------|-------|------------|
| `CircuitError` | qubit index out of range | Use valid qubit index |
| `CircuitError` | control == target | Use different qubits |

---

## Contract 3: Measure Qubits

### Purpose
Collapse qubit superposition and record result in classical bit.

### Signature
```python
circuit.measure(qubit: int, classical_bit: int) -> None
circuit.measure_all() -> None  # Convenience: measure all qubits
```

### Parameters
| Name | Type | Constraint | Description |
|------|------|------------|-------------|
| qubit | int | 0 ≤ qubit < num_qubits | Qubit to measure |
| classical_bit | int | 0 ≤ cbit < num_classical_bits | Where to store result |

### Example
```python
# Measure qubit 0 → classical bit 0
circuit.measure(0, 0)

# Measure all qubits (adds classical register if needed)
circuit.measure_all()
```

### Notes
- Measurement should be the **last operation** on a qubit
- Cannot apply gates after measurement on same qubit

---

## Contract 4: Run on Local Simulator

### Purpose
Execute circuit locally without IBM Quantum account.

### Signature
```python
from qiskit.primitives import StatevectorSampler

sampler = StatevectorSampler()
job = sampler.run(circuits: list[QuantumCircuit], shots: int = 1000)
result = job.result()
```

### Parameters
| Name | Type | Default | Description |
|------|------|---------|-------------|
| circuits | list[QuantumCircuit] | - | Circuits to execute |
| shots | int | 1000 | Number of measurement repetitions |

### Returns
`PrimitiveResult` with `.get_counts()` method

### Example
```python
from qiskit import QuantumCircuit
from qiskit.primitives import StatevectorSampler

circuit = QuantumCircuit(1, 1)
circuit.h(0)
circuit.measure(0, 0)

sampler = StatevectorSampler()
job = sampler.run([circuit])
result = job.result()
counts = result[0].data.meas.get_counts()
# {'0': 498, '1': 502}
```

---

## Contract 5: Run on IBM Hardware

### Purpose
Execute circuit on real quantum hardware.

### Prerequisites
- IBM Quantum account created
- API token saved or provided

### Signature
```python
from qiskit_ibm_runtime import QiskitRuntimeService, SamplerV2

service = QiskitRuntimeService(channel="ibm_quantum", token=token)
backend = service.least_busy(operational=True, simulator=False)
sampler = SamplerV2(backend)
job = sampler.run(circuits: list[QuantumCircuit])
result = job.result()
```

### Parameters
| Name | Type | Required | Description |
|------|------|----------|-------------|
| channel | str | Yes | "ibm_quantum" for free tier |
| token | str | Yes* | API token (*or use saved credentials) |

### Example
```python
import os
from qiskit import QuantumCircuit
from qiskit_ibm_runtime import QiskitRuntimeService, SamplerV2

# Get token from environment
token = os.environ.get("IBM_QUANTUM_TOKEN")

# Connect to IBM Quantum
service = QiskitRuntimeService(channel="ibm_quantum", token=token)

# Select least busy real quantum computer
backend = service.least_busy(operational=True, simulator=False)
print(f"Running on: {backend.name}")

# Create and run circuit
circuit = QuantumCircuit(1, 1)
circuit.h(0)
circuit.measure(0, 0)

sampler = SamplerV2(backend)
job = sampler.run([circuit])

# Wait for result (may take minutes due to queue)
result = job.result()
counts = result[0].data.meas.get_counts()
```

### Errors
| Error | Cause | Resolution |
|-------|-------|------------|
| `IBMNotAuthorizedError` | Invalid/expired token | Refresh token from IBM Quantum dashboard |
| `IBMRuntimeError` | No backends available | Try later or use simulator |
| `ConnectionError` | No internet | Use local simulator |

---

## Contract 6: Visualize Results

### Purpose
Display measurement outcomes as histogram.

### Signature
```python
from qiskit.visualization import plot_histogram
import matplotlib.pyplot as plt

fig = plot_histogram(counts: dict, title: str = None)
plt.savefig(filename: str)
plt.show()
```

### Parameters
| Name | Type | Required | Description |
|------|------|----------|-------------|
| counts | dict | Yes | {"outcome": frequency} from result |
| title | str | No | Chart title |
| filename | str | No | Path to save image |

### Example
```python
from qiskit.visualization import plot_histogram
import matplotlib.pyplot as plt

counts = {"0": 498, "1": 502}

plot_histogram(counts, title="Superposition Measurement")
plt.tight_layout()
plt.savefig("superposition_results.png", dpi=150)
plt.show()
```

### Output
Bar chart showing measurement outcome frequencies with percentages.

---

## Error Handling Contract

### Pattern
```python
def run_with_fallback(circuit, prefer_hardware=True):
    """
    Run circuit on hardware if available, otherwise fall back to simulator.
    """
    if prefer_hardware:
        try:
            token = os.environ.get("IBM_QUANTUM_TOKEN")
            if not token:
                raise ValueError("No token configured")
            
            service = QiskitRuntimeService(channel="ibm_quantum", token=token)
            backend = service.least_busy(operational=True, simulator=False)
            sampler = SamplerV2(backend)
            print(f"🔷 Running on real hardware: {backend.name}")
            
        except Exception as e:
            print(f"⚠️  Hardware unavailable: {e}")
            print("📱 Falling back to local simulator...")
            sampler = StatevectorSampler()
    else:
        sampler = StatevectorSampler()
        print("📱 Running on local simulator")
    
    job = sampler.run([circuit])
    return job.result()
```

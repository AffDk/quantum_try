# Data Model: Quantum Computing Demo

**Phase 1 Output** | **Date**: 2026-01-20 | **Branch**: `001-quantum-demo`

## Overview

This document defines the core quantum computing entities used in the demo. Each entity maps to fundamental quantum mechanics concepts and their Qiskit representations.

---

## Entities

### 1. Qubit

The fundamental unit of quantum information.

**Conceptual Definition**:
- A qubit can exist in states |0⟩, |1⟩, or any superposition α|0⟩ + β|1⟩
- |α|² + |β|² = 1 (probability amplitudes must sum to 1)
- Measurement collapses superposition to |0⟩ or |1⟩ with probabilities |α|² and |β|²

**State Representation**:
```
|0⟩ = [1, 0]ᵀ  (column vector)
|1⟩ = [0, 1]ᵀ  (column vector)
|+⟩ = [1/√2, 1/√2]ᵀ  (equal superposition)
```

**Qiskit Mapping**:
- Created implicitly via `QuantumCircuit(n)` where n = number of qubits
- Initial state: all qubits start in |0⟩
- State vector accessible via `Statevector.from_instruction(circuit)`

---

### 2. Quantum Gate

An operation that transforms qubit states.

**Core Gates for Demo**:

| Gate | Symbol | Matrix | Effect |
|------|--------|--------|--------|
| Hadamard | H | [[1,1],[1,-1]]/√2 | Creates equal superposition |
| Pauli-X | X | [[0,1],[1,0]] | Bit flip (NOT gate) |
| Pauli-Z | Z | [[1,0],[0,-1]] | Phase flip |
| CNOT | CX | 4×4 matrix | Entangles two qubits |

**Qiskit Mapping**:
```python
circuit.h(qubit)      # Hadamard
circuit.x(qubit)      # Pauli-X  
circuit.z(qubit)      # Pauli-Z
circuit.cx(control, target)  # CNOT
```

---

### 3. Quantum Circuit

A sequence of gates applied to qubits, ending with measurement.

**Attributes**:
| Attribute | Type | Description |
|-----------|------|-------------|
| num_qubits | int | Number of quantum bits |
| num_classical_bits | int | Number of classical bits for measurement |
| gates | list | Ordered sequence of gate operations |
| measurements | list | Which qubits to measure into which classical bits |

**Qiskit Mapping**:
```python
from qiskit import QuantumCircuit

circuit = QuantumCircuit(num_qubits, num_classical_bits)
circuit.h(0)           # Add gate
circuit.measure(0, 0)  # Measure qubit 0 → classical bit 0
```

**Circuit Diagram** (Qiskit ASCII representation):
```
     ┌───┐┌─┐
q_0: ┤ H ├┤M├
     └───┘└╥┘
c: 1/══════╩═
           0
```

---

### 4. Measurement Result

The outcome of running a quantum circuit.

**Attributes**:
| Attribute | Type | Description |
|-----------|------|-------------|
| counts | dict | Mapping of bitstring → frequency |
| shots | int | Number of times circuit was executed |
| backend | str | Where the circuit ran (simulator/hardware) |

**Example**:
```python
{
    "counts": {"0": 512, "1": 488},
    "shots": 1000,
    "backend": "ibm_brisbane"
}
```

**Interpretation**:
- "0" appeared 512 times (51.2%)
- "1" appeared 488 times (48.8%)
- Expected for superposition: ~50/50 split

---

### 5. Backend

The execution target for quantum circuits.

**Types**:
| Type | Description | Use Case |
|------|-------------|----------|
| StatevectorSampler | Local simulator (exact) | Learning, debugging |
| AerSimulator | Local simulator (with noise) | Realistic testing |
| IBM QPU | Real quantum hardware | Final demonstration |

**Qiskit Mapping**:
```python
# Local simulator
from qiskit.primitives import StatevectorSampler
sampler = StatevectorSampler()

# IBM hardware
from qiskit_ibm_runtime import QiskitRuntimeService, SamplerV2
service = QiskitRuntimeService()
backend = service.least_busy(operational=True, simulator=False)
sampler = SamplerV2(backend)
```

---

### 6. Job

A submitted circuit execution request.

**States**:
```
QUEUED → RUNNING → COMPLETED
                 ↘ FAILED
                 ↘ CANCELLED
```

**Attributes**:
| Attribute | Type | Description |
|-----------|------|-------------|
| job_id | str | Unique identifier |
| status | enum | Current state |
| result | MeasurementResult | Output (when completed) |
| queue_position | int | Position in queue (if queued) |

**Qiskit Mapping**:
```python
job = sampler.run([circuit])
status = job.status()
result = job.result()  # Blocks until complete
```

---

## Entity Relationships

```
┌─────────────┐     contains      ┌─────────────┐
│   Circuit   │─────────────────▶│    Qubit    │
└─────────────┘                   └─────────────┘
       │                                 │
       │ contains                        │ transformed by
       ▼                                 ▼
┌─────────────┐                   ┌─────────────┐
│ Measurement │                   │    Gate     │
└─────────────┘                   └─────────────┘
       │
       │ produces
       ▼
┌─────────────┐     runs on       ┌─────────────┐
│    Job      │◀─────────────────│   Backend   │
└─────────────┘                   └─────────────┘
       │
       │ returns
       ▼
┌─────────────┐
│   Result    │
└─────────────┘
```

---

## Validation Rules

1. **Qubit indices** must be in range `[0, num_qubits - 1]`
2. **Classical bit indices** must be in range `[0, num_classical_bits - 1]`
3. **Measurement** must happen after all gates on a qubit
4. **CNOT control and target** must be different qubits
5. **Shots** must be positive integer (typically 1000-8192)

# Quantum Computing Glossary

A beginner-friendly guide to quantum computing terminology used in this demo.

---

## Core Concepts

### Qubit (Quantum Bit)
The fundamental unit of quantum information. Unlike a classical bit (which is either 0 or 1), a qubit can exist in a **superposition** of both states simultaneously.

**Notation**: 
- |0⟩ (pronounced "ket zero") — the zero state
- |1⟩ (pronounced "ket one") — the one state
- α|0⟩ + β|1⟩ — superposition of both states

**Analogy**: Imagine a coin spinning in the air — it's both heads AND tails until it lands.

---

### Superposition
A quantum state where a qubit exists in multiple states at the same time. Only when measured does it "collapse" to a definite value.

**Example**: A qubit in equal superposition has 50% chance of measuring |0⟩ and 50% chance of measuring |1⟩.

**Why it matters**: This is what makes quantum computers powerful — they can explore many possibilities simultaneously.

---

### Entanglement
A phenomenon where two or more qubits become correlated in such a way that the state of one instantly affects the other, regardless of distance.

**Example**: Two entangled qubits in a Bell state will always measure to the same value — either both |00⟩ or both |11⟩, never |01⟩ or |10⟩.

**Why it matters**: Entanglement enables quantum algorithms to solve problems that classical computers cannot.

---

### Measurement
The act of observing a qubit's state. Measurement causes superposition to "collapse" — the qubit is forced to choose a definite state (|0⟩ or |1⟩).

**Key insight**: You cannot know a qubit's exact superposition state — you can only measure its final collapsed state.

---

### Quantum Gate
An operation that transforms qubit states. Gates are the quantum equivalent of classical logic gates (AND, OR, NOT).

**Common Gates**:
| Gate | Symbol | Effect |
|------|--------|--------|
| Hadamard | H | Creates superposition |
| Pauli-X | X | Flips |0⟩ ↔ |1⟩ (like NOT) |
| Pauli-Z | Z | Flips the phase |
| CNOT | CX | Entangles two qubits |

---

### Quantum Circuit
A sequence of quantum gates applied to qubits, typically ending with measurement. It's the quantum equivalent of a classical circuit diagram.

**Example**:
```
     ┌───┐┌─┐
q_0: ┤ H ├┤M├
     └───┘└╥┘
c: 1/══════╩═
           0
```
This circuit applies a Hadamard gate to qubit 0, then measures it.

---

## Gates Explained

### Hadamard Gate (H)
Creates equal superposition from a definite state.

- |0⟩ → |+⟩ = (|0⟩ + |1⟩)/√2
- |1⟩ → |−⟩ = (|0⟩ − |1⟩)/√2

**When to use**: Whenever you want a qubit to be in "both states at once."

---

### Pauli-X Gate (X)
The quantum NOT gate — flips the qubit state.

- |0⟩ → |1⟩
- |1⟩ → |0⟩

**When to use**: When you want to flip a qubit's value.

---

### Pauli-Z Gate (Z)
Adds a phase of π (180°) to the |1⟩ component, leaving |0⟩ unchanged.

- |0⟩ → |0⟩
- |1⟩ → −|1⟩ (equivalent to e^(iπ)|1⟩)

**Understanding "phase flip"**:

Yes, this is exactly like the phase in polar coordinates of a complex number! Each amplitude (α, β) is a complex number that can be written as:
- α = |α| · e^(iθ₀) — magnitude × phase factor
- β = |β| · e^(iθ₁) — magnitude × phase factor

The Z gate multiplies β by −1 = e^(iπ), which rotates β by 180° in the complex plane:
- Before: β = |β| · e^(iθ₁)
- After:  β' = |β| · e^(i(θ₁+π))

**Critical insight — phase ≠ probability**:

The Z gate does **NOT** change measurement probabilities because:
- Probability of |0⟩ = |α|² (magnitude squared — unchanged)
- Probability of |1⟩ = |β|² = |−β|² (magnitude squared — still unchanged!)

The phase is "hidden" inside the complex number and doesn't affect |β|².

**So why does phase matter?**

Phase becomes observable through **interference**. When you apply gates like Hadamard after Z, the phases combine constructively or destructively:

```
|+⟩ = (|0⟩ + |1⟩)/√2  →  H  →  |0⟩  (constructive interference)
|−⟩ = (|0⟩ − |1⟩)/√2  →  H  →  |1⟩  (destructive interference)
```

The Z gate converts |+⟩ to |−⟩, which then gives completely different results after the next H gate!

**When to use**: Quantum algorithms that exploit interference (Deutsch-Jozsa, Grover's search, phase estimation).

---

### CNOT Gate (CX, Controlled-NOT)
A two-qubit gate that flips the target qubit IF the control qubit is |1⟩.

| Control | Target | → | Control | Target |
|---------|--------|---|---------|--------|
| 0 | 0 | → | 0 | 0 |
| 0 | 1 | → | 0 | 1 |
| 1 | 0 | → | 1 | 1 |
| 1 | 1 | → | 1 | 0 |

**When to use**: Creating entanglement between two qubits.

---

## States

### |0⟩ (Ket Zero)
The "ground state" — equivalent to classical 0.

**Vector representation**: [1, 0]ᵀ

---

### |1⟩ (Ket One)
The "excited state" — equivalent to classical 1.

**Vector representation**: [0, 1]ᵀ

---

### |+⟩ (Ket Plus)
Equal superposition with positive phase.

**Formula**: (|0⟩ + |1⟩)/√2

**Measurement**: 50% chance of |0⟩, 50% chance of |1⟩

---

### |−⟩ (Ket Minus)
Equal superposition with negative phase.

**Formula**: (|0⟩ − |1⟩)/√2

**Measurement**: Still 50% chance of |0⟩, 50% chance of |1⟩ (phase doesn't affect measurement probability)

---

### Bell State (|Φ+⟩)
A maximally entangled state of two qubits.

**Formula**: (|00⟩ + |11⟩)/√2

**Measurement**: 50% chance of |00⟩, 50% chance of |11⟩ — but NEVER |01⟩ or |10⟩

**How to create**:
1. Apply Hadamard to qubit 0
2. Apply CNOT with qubit 0 as control, qubit 1 as target

---

## Hardware Terms

### Backend
The execution target for a quantum circuit — either a simulator (software) or a real quantum processor (hardware).

**Types in this demo**:
- `StatevectorSampler` — Local simulator (exact, no noise)
- IBM QPU (e.g., `ibm_brisbane`) — Real quantum hardware

---

### Shot
A single execution of a quantum circuit. Since measurement is probabilistic, we typically run many shots (e.g., 1000) and count the outcomes.

**Example**: Running 1000 shots on a superposition circuit might give {"0": 498, "1": 502}.

---

### Job
A submitted request to execute a quantum circuit. On IBM Quantum, jobs are queued and processed when hardware is available.

**States**: QUEUED → RUNNING → COMPLETED (or FAILED)

---

### Noise
Random errors that occur in real quantum hardware due to environmental interference. This is why real results aren't exactly 50/50.

**Causes**:
- Decoherence — qubits losing their quantum properties over time
- Gate errors — imperfect gate operations
- Measurement errors — incorrect readout

---

## Mathematical Notation

### Ket Notation (|ψ⟩)
Standard notation for quantum states. The |⟩ symbol is called a "ket."

**Examples**:
- |0⟩ — the zero state
- |ψ⟩ — a general quantum state (psi)
- |Φ+⟩ — a Bell state (Phi plus)

---

### Amplitude (α, β)
Complex numbers that describe the probability of each state in superposition.

**Rule**: |α|² + |β|² = 1 (probabilities must sum to 1)

**Example**: For |+⟩ = (|0⟩ + |1⟩)/√2, both amplitudes are 1/√2, and |1/√2|² = 0.5.

---

### Probability
The chance of measuring a particular outcome.

**Formula**: Probability of |0⟩ = |α|²

**Example**: If α = 1/√2, probability = |1/√2|² = 0.5 = 50%

---

## See Also

- [IBM Quantum Learning](https://learning.quantum.ibm.com/) — Free courses
- [Qiskit Textbook](https://qiskit.org/learn/) — In-depth tutorials
- [Wikipedia: Quantum Computing](https://en.wikipedia.org/wiki/Quantum_computing) — General overview

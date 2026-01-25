# 🔗 Entanglement Tutorial

> **Understanding quantum entanglement — "spooky action at a distance"**

This tutorial explains the `02_entanglement.py` example, covering one of the most fascinating phenomena in quantum physics.

---

## What Are We Testing?

This example tests **quantum entanglement** using the **Bell state**. We're verifying that:

1. Two qubits become **perfectly correlated** after entanglement
2. We **predominantly** observe `|00⟩` and `|11⟩` — rarely `|01⟩` or `|10⟩`
3. The correlation is instantaneous and cannot be explained classically
4. **Real IBM hardware** shows high fidelity entanglement (with some noise)

> **Note**: On a perfect simulator, you'll see *only* |00⟩ and |11⟩. On real hardware, small amounts of |01⟩ and |10⟩ appear due to gate errors — this is normal!

---

## What is Entanglement?

Entanglement is a quantum phenomenon where two or more particles become **correlated** in such a way that:

- Measuring one particle **instantly** affects what you'll measure on the other
- This happens regardless of the **distance** between them
- Einstein called it "spooky action at a distance"

```mermaid
flowchart LR
    subgraph Before["Before Entanglement"]
        Q1A["Qubit 1: |0⟩"]
        Q2A["Qubit 2: |0⟩"]
    end
    
    subgraph Entangle["Entanglement Process"]
        H["H gate"] --> CNOT["CNOT gate"]
    end
    
    subgraph After["After Entanglement"]
        Bell["|Φ+⟩ = (|00⟩ + |11⟩)/√2"]
    end
    
    Before --> Entangle --> After
```

---

## The Bell State Circuit

```mermaid
flowchart LR
    subgraph Initial["Initial State"]
        I["|00⟩"]
    end
    
    subgraph Step1["Step 1: Hadamard"]
        H["H on q0"]
        S1["(|00⟩ + |10⟩)/√2"]
    end
    
    subgraph Step2["Step 2: CNOT"]
        CX["CNOT"]
        S2["(|00⟩ + |11⟩)/√2"]
    end
    
    subgraph Measure["Measurement"]
        M["📏"]
    end
    
    subgraph Result["Result"]
        R00["|00⟩ (50%)"]
        R11["|11⟩ (50%)"]
    end
    
    I --> H --> S1 --> CX --> S2 --> M
    M --> R00
    M --> R11
```

---

## Step-by-Step Breakdown

### Initial State: |00⟩

Both qubits start in the |0⟩ state:

$$|00\rangle = |0\rangle \otimes |0\rangle = \begin{pmatrix} 1 \\ 0 \\ 0 \\ 0 \end{pmatrix}$$

### Step 1: Hadamard on Qubit 0

Apply H to the first qubit:

$$H \otimes I |00\rangle = \frac{1}{\sqrt{2}}(|0\rangle + |1\rangle) \otimes |0\rangle = \frac{1}{\sqrt{2}}(|00\rangle + |10\rangle)$$

```mermaid
flowchart LR
    A["|00⟩"] -->|"H ⊗ I"| B["(|00⟩ + |10⟩)/√2"]
    
    style A fill:#e1f5fe
    style B fill:#c8e6c9
```

Now qubit 0 is in superposition, but qubit 1 is still definitely |0⟩.

### Step 2: CNOT Gate

The CNOT (Controlled-NOT) flips qubit 1 **only when** qubit 0 is |1⟩:

$$\text{CNOT} \frac{1}{\sqrt{2}}(|00\rangle + |10\rangle) = \frac{1}{\sqrt{2}}(|00\rangle + |11\rangle) = |\Phi^+\rangle$$

```mermaid
flowchart TB
    subgraph CNOT["CNOT Truth Table"]
        T1["|00⟩ → |00⟩ ✓"]
        T2["|01⟩ → |01⟩"]
        T3["|10⟩ → |11⟩ ← FLIP!"]
        T4["|11⟩ → |10⟩"]
    end
```

**Result**: The Bell state |Φ+⟩ — the qubits are now entangled!

---

## The CNOT Gate Explained

```mermaid
flowchart TB
    subgraph Circuit["CNOT Circuit Symbol"]
        direction LR
        C["●<br/>Control"]
        T["⊕<br/>Target"]
        C --- T
    end
    
    subgraph Action["What CNOT Does"]
        A1["If control = |0⟩"] --> A2["Target unchanged"]
        B1["If control = |1⟩"] --> B2["Target FLIPPED"]
    end
```

### Matrix Representation

$$\text{CNOT} = \begin{pmatrix} 1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 0 & 1 \\ 0 & 0 & 1 & 0 \end{pmatrix}$$

---

## Why Entanglement is Special

```mermaid
flowchart TB
    subgraph Classical["Classical Correlation"]
        C1["Put matching socks in 2 boxes"]
        C2["Send boxes far apart"]
        C3["Open one → know the other"]
        C4["BUT: Already decided at packing!"]
    end
    
    subgraph Quantum["Quantum Entanglement"]
        Q1["Create Bell state"]
        Q2["Separate qubits far apart"]
        Q3["Measure one → other collapses"]
        Q4["NOT decided in advance!"]
        Q5["Proven by Bell's Theorem"]
    end
    
    style Classical fill:#ffcccc
    style Quantum fill:#ccffcc
```

### The Key Difference

| Classical Correlation | Quantum Entanglement |
|-----------------------|----------------------|
| Values decided when created | Values undefined until measured |
| Information is "hidden" | Truly no definite value exists |
| Obeys Bell's inequality | Violates Bell's inequality |
| Can be simulated classically | Cannot be simulated classically |

---

## Measurement Outcomes

```mermaid
sequenceDiagram
    participant A as Alice's Qubit
    participant B as Bob's Qubit
    participant M as Measurement
    
    Note over A,B: Entangled state:<br/>(|00⟩ + |11⟩)/√2
    
    A->>M: Alice measures
    
    alt 50% probability
        M->>A: Result: 0
        M->>B: Bob's qubit → |0⟩
        Note over B: Guaranteed to measure 0!
    else 50% probability
        M->>A: Result: 1
        M->>B: Bob's qubit → |1⟩
        Note over B: Guaranteed to measure 1!
    end
```

### Expected Distribution

| Outcome | Probability | Meaning |
|---------|-------------|---------|
| \|00⟩ | 50% | Both qubits measured as 0 |
| \|11⟩ | 50% | Both qubits measured as 1 |
| \|01⟩ | 0% | Never happens! |
| \|10⟩ | 0% | Never happens! |

---

## What the Code Does

```mermaid
flowchart TD
    subgraph Code["Python Code"]
        A["QuantumCircuit(2, 2)"] --> B["circuit.h(0)"]
        B --> C["circuit.cx(0, 1)"]
        C --> D["circuit.measure([0,1], [0,1])"]
        D --> E["run_circuit(shots=1024)"]
    end
    
    subgraph Results["Expected Results"]
        R1["{'00': ~512, '11': ~512}"]
        R2["No '01' or '10'!"]
    end
    
    E --> Results
```

### Code Walkthrough

```python
# Create circuit with 2 qubits and 2 classical bits
circuit = QuantumCircuit(2, 2, name="Bell State")

# Step 1: Hadamard on qubit 0
circuit.h(0)  # |00⟩ → (|00⟩ + |10⟩)/√2

# Step 2: CNOT with qubit 0 as control, qubit 1 as target
circuit.cx(0, 1)  # → (|00⟩ + |11⟩)/√2

# Step 3: Measure both qubits
circuit.measure([0, 1], [0, 1])
```

---

## The Four Bell States

There are actually **four** maximally entangled Bell states:

```mermaid
flowchart TB
    subgraph BellStates["The Four Bell States"]
        B1["|Φ+⟩ = (|00⟩ + |11⟩)/√2<br/>← We create this one!"]
        B2["|Φ-⟩ = (|00⟩ - |11⟩)/√2"]
        B3["|Ψ+⟩ = (|01⟩ + |10⟩)/√2"]
        B4["|Ψ-⟩ = (|01⟩ - |10⟩)/√2"]
    end
    
    style B1 fill:#c8e6c9
```

| Bell State | Correlation | Create with |
|------------|-------------|-------------|
| \|Φ+⟩ | Same (00 or 11) | H + CNOT |
| \|Φ-⟩ | Same with phase | H + Z + CNOT |
| \|Ψ+⟩ | Opposite (01 or 10) | H + CNOT + X |
| \|Ψ-⟩ | Opposite with phase | H + Z + CNOT + X |

---

## Applications of Entanglement

```mermaid
mindmap
  root((Entanglement))
    Quantum Teleportation
      Transfer quantum states
      Requires classical channel too
    Quantum Cryptography
      QKD protocols
      Detect eavesdroppers
    Quantum Computing
      Error correction
      Multi-qubit gates
    Quantum Sensing
      Enhanced precision
      Gravitational wave detection
    Quantum Networks
      Quantum internet
      Distributed computing
```

---

## Running the Example

```bash
# Make sure environment is activated
.venv\Scripts\Activate.ps1  # Windows
source .venv/bin/activate    # macOS/Linux

# Ensure IBM Quantum token is set (PowerShell)
$env:IBM_QUANTUM_TOKEN = "your-token-here"

# Run the entanglement demo
python quantum_demo/examples/02_entanglement.py
```

### Expected Output

The example runs on **both** the simulator (ideal) and real IBM hardware:

```
============================================================
  QUANTUM ENTANGLEMENT DEMO
============================================================

Circuit diagram:
----------------------------------------
     ┌───┐     ┌─┐
q_0: ┤ H ├──●──┤M├───
     └───┘┌─┴─┐└╥┘┌─┐
q_1: ─────┤ X ├─╫─┤M├
          └───┘ ║ └╥┘
c: 2/═══════════╩══╩═
                0  1
----------------------------------------

────────────────────────────────────────────────────────────
📱 SIMULATOR RUN (baseline)
────────────────────────────────────────────────────────────
Simulator Results:
┌────────┬───────┬────────────┐
│ State  │ Count │ Percentage │
├────────┼───────┼────────────┤
│ |00⟩  │   523 │     51.1%  │
│ |11⟩  │   501 │     48.9%  │
└────────┴───────┴────────────┘
  ✓ PERFECT CORRELATION! No |01⟩ or |10⟩ observed.

────────────────────────────────────────────────────────────
🔷 REAL HARDWARE RUN
────────────────────────────────────────────────────────────
Selected backend: ibm_fez
Submitting job to IBM Quantum...
Waiting for results...

Hardware Results:
┌────────┬───────┬────────────┐
│ State  │ Count │ Percentage │
├────────┼───────┼────────────┤
│ |00⟩  │   487 │     47.6%  │
│ |11⟩  │   502 │     49.0%  │
│ |01⟩  │    18 │      1.8%  │
│ |10⟩  │    17 │      1.7%  │
└────────┴───────┴────────────┘
  ✓ Hardware fidelity: 96.6%
  Note: 35 errors due to hardware noise - this is normal!

  🔷 You just ran on a REAL quantum computer!
============================================================
```

> **Note**: The ~3-4% error rate on real hardware is typical and actually quite good! This noise comes from imperfect gates, decoherence, and measurement errors.

---

## Hardware Noise: Why It's Actually Interesting

```mermaid
flowchart TB
    subgraph Noise["Sources of Hardware Noise"]
        G["Gate Errors<br/>~0.1-1% per gate"]
        D["Decoherence<br/>Qubits lose state"]
        M["Measurement Errors<br/>Wrong readout"]
        C["Crosstalk<br/>Qubits interfere"]
    end
    
    subgraph Effect["Effect on Entanglement"]
        E1["Some |01⟩ and |10⟩ appear"]
        E2["Fidelity < 100%"]
        E3["Still clearly entangled!"]
    end
    
    Noise --> Effect
    
    style Effect fill:#e8f5e9
```

| Error Type | Cause | Mitigation |
|------------|-------|------------|
| Gate errors | Imperfect pulse calibration | Error correction |
| Decoherence | Qubit interacts with environment | Faster circuits |
| Measurement | Readout noise | Multiple shots |

---

## Key Takeaways

| What We Test | What It Proves |
|--------------|----------------|
| H + CNOT creates Bell state | Entanglement generation works |
| Mostly 00 and 11 outcomes | Qubits are strongly correlated |
| 50/50 distribution | Each outcome is equally likely |
| Rare 01 or 10 on hardware | Real devices have noise |
| High fidelity (>95%) | Modern hardware is excellent |

---

## The EPR Paradox and Bell's Theorem

In 1935, Einstein, Podolsky, and Rosen (EPR) argued that quantum mechanics must be incomplete because entanglement seemed to allow faster-than-light communication.

In 1964, John Bell proved that **no local hidden variable theory** can reproduce quantum mechanical predictions. Experiments have consistently shown that **quantum mechanics is correct** — entanglement is real and cannot be explained by classical physics.

```mermaid
timeline
    title History of Entanglement
    1935 : EPR paper questions quantum mechanics
    1964 : Bell's theorem shows quantum is different
    1982 : Aspect experiments confirm Bell violations
    2022 : Nobel Prize for entanglement experiments
```

---

## Further Reading

- [Qiskit Textbook: Entanglement](https://qiskit.org/learn/)
- [Bell's Theorem on Wikipedia](https://en.wikipedia.org/wiki/Bell%27s_theorem)
- [IBM Quantum Learning: Entanglement](https://learning.quantum.ibm.com/)

---

## Next Steps

You've already run on real hardware! 🎉 Continue to the [Hello Quantum Tutorial](03_hello_quantum_tutorial.md) for more advanced techniques and understanding of quantum hardware behavior.

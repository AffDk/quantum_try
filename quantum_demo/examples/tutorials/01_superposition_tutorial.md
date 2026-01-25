# 🔮 Superposition Tutorial

> **Understanding quantum superposition through code**

This tutorial explains the `01_superposition.py` example in depth, covering the physics, mathematics, and practical implementation.

---

## What Are We Testing?

This example tests the **fundamental quantum behavior of superposition** using the **Hadamard gate**. We're verifying that:

1. A qubit put into superposition produces **random 50/50 outcomes**
2. **Real IBM quantum hardware** produces results matching theoretical predictions
3. We can compare **simulator** (ideal) vs **hardware** (real-world) results
4. The measurement process collapses superposition properly

---

## The Circuit Flow

```mermaid
flowchart LR
    subgraph Initial["Initial State"]
        Q0["|0⟩"]
    end
    
    subgraph Gate["Hadamard Gate"]
        H["H"]
    end
    
    subgraph Super["Superposition"]
        S["|+⟩ = (|0⟩ + |1⟩)/√2"]
    end
    
    subgraph Measure["Measurement"]
        M["📏 Measure"]
    end
    
    subgraph Result["Classical Result"]
        R0["0 (50%)"]
        R1["1 (50%)"]
    end
    
    Q0 --> H --> S --> M
    M --> R0
    M --> R1
```

---

## Classical vs Quantum Bits

```mermaid
flowchart TB
    subgraph Classical["Classical Bit"]
        C0["0"] 
        C1["1"]
        C0 -.->|"OR"| C1
    end
    
    subgraph Quantum["Quantum Bit (Qubit)"]
        Q["α|0⟩ + β|1⟩"]
        Q0["50% → |0⟩"]
        Q1["50% → |1⟩"]
        Q -->|"Measure"| Q0
        Q -->|"Measure"| Q1
    end
    
    style Classical fill:#ffcccc
    style Quantum fill:#ccffcc
```

| Property | Classical Bit | Qubit in Superposition |
|----------|--------------|------------------------|
| State | 0 **OR** 1 | 0 **AND** 1 simultaneously |
| Before reading | Definite value | Probability cloud |
| After reading | Same value | Collapses to 0 or 1 |
| Randomness | Pseudo-random | True quantum randomness |

---

## The Bloch Sphere Visualization

The qubit state can be visualized on a **Bloch sphere** — a 3D representation where:

```mermaid
flowchart TB
    subgraph Sphere["Bloch Sphere States"]
        direction TB
        N["|0⟩ (North Pole)"]
        S["|1⟩ (South Pole)"]
        E["|+⟩ (Equator - X+)"]
        W["|-⟩ (Equator - X-)"]
    end
    
    subgraph Transform["Hadamard Transform"]
        H1["|0⟩"] -->|"H gate"| H2["|+⟩"]
        H3["North Pole"] -->|"90° rotation"| H4["Equator"]
    end
```

- **|0⟩** = North pole (pointing up)
- **|1⟩** = South pole (pointing down)  
- **|+⟩** = Equator (equal superposition) ← **This is what we create!**

---

## The Hadamard Gate: Mathematical Action

```mermaid
flowchart LR
    subgraph Input["Input States"]
        I0["|0⟩ = [1, 0]ᵀ"]
        I1["|1⟩ = [0, 1]ᵀ"]
    end
    
    subgraph Hadamard["H Matrix"]
        M["1/√2 × [[1,1],[1,-1]]"]
    end
    
    subgraph Output["Output States"]
        O0["|+⟩ = [1/√2, 1/√2]ᵀ"]
        O1["|-⟩ = [1/√2, -1/√2]ᵀ"]
    end
    
    I0 --> M --> O0
    I1 --> M --> O1
```

### Matrix Representation

The Hadamard gate is represented by this matrix:

$$H = \frac{1}{\sqrt{2}} \begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}$$

### Applying H to |0⟩

$$H|0\rangle = \frac{1}{\sqrt{2}} \begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix} \begin{pmatrix} 1 \\ 0 \end{pmatrix} = \frac{1}{\sqrt{2}} \begin{pmatrix} 1 \\ 1 \end{pmatrix} = |+\rangle$$

This gives us equal amplitudes for |0⟩ and |1⟩, meaning 50% probability each.

---

## The Measurement Process

```mermaid
sequenceDiagram
    participant Q as Qubit
    participant S as Superposition |+⟩
    participant M as Measurement Device
    participant C as Classical Bit
    
    Q->>S: Apply H gate
    Note over S: State: (|0⟩ + |1⟩)/√2<br/>Both 0 and 1!
    
    S->>M: Measure qubit
    Note over M: Wave function collapse!
    
    alt 50% probability
        M->>C: Result: 0
    else 50% probability
        M->>C: Result: 1
    end
    
    Note over C: Superposition destroyed<br/>Result is definite now
```

### The Born Rule

The probability of measuring a state is the **square of its amplitude**:

- Amplitude of |0⟩ in |+⟩: $\frac{1}{\sqrt{2}}$
- Probability: $\left|\frac{1}{\sqrt{2}}\right|^2 = \frac{1}{2} = 50\%$

---

## What the Code Actually Does

```mermaid
flowchart TD
    subgraph Code["Python Code Execution"]
        A["1. QuantumCircuit(1, 1)"] --> B["2. circuit.h(0)"]
        B --> C["3. circuit.measure(0, 0)"]
        C --> D["4. run_circuit(shots=1024)"]
        D --> E["5. Count outcomes"]
    end
    
    subgraph Physics["Quantum Physics"]
        P1["Create |0⟩ state"] --> P2["Apply Hadamard → |+⟩"]
        P2 --> P3["Superposition exists"]
        P3 --> P4["Repeat 1024 times"]
        P4 --> P5["~512 zeros, ~512 ones"]
    end
    
    A -.-> P1
    B -.-> P2
    C -.-> P3
    D -.-> P4
    E -.-> P5
```

### Code Walkthrough

```python
# Create a quantum circuit with 1 qubit and 1 classical bit
circuit = QuantumCircuit(1, 1, name="Superposition Demo")

# Qubit starts in |0⟩ automatically

# Apply Hadamard gate to create superposition
circuit.h(0)  # H|0⟩ = (|0⟩ + |1⟩) / √2

# Measure the qubit - collapses superposition
circuit.measure(0, 0)
```

---

## Expected vs Actual Results

### Ideal Distribution

| Outcome | Probability | Expected Count (1024 shots) |
|---------|-------------|------------------------------|
| 0 | 50% | ~512 |
| 1 | 50% | ~512 |

### What You'll Actually See

Something like `{'0': 498, '1': 526}` — not exactly 50/50 due to **statistical variation**, but close!

The standard deviation for 1024 shots is approximately:
$$\sigma = \sqrt{1024 \times 0.5 \times 0.5} \approx 16$$

So results within ±32 of 512 are normal.

---

## Why This Matters

```mermaid
mindmap
  root((Superposition))
    Quantum Parallelism
      Process 2^n states at once
      Exponential speedup potential
    Quantum Algorithms
      Grover's Search
      Shor's Factoring
      Quantum ML
    True Randomness
      Cryptography
      Monte Carlo
      Gaming
    Foundation
      Entanglement requires it
      Quantum error correction
      All quantum computing
```

### Applications of Superposition

1. **Quantum Parallelism**: Process many inputs simultaneously
2. **Quantum Random Number Generators**: True randomness from physics
3. **Quantum Cryptography**: Secure key distribution
4. **Search Algorithms**: Grover's algorithm uses superposition to search faster

---

## Running the Example

```bash
# Make sure environment is activated
.venv\Scripts\Activate.ps1  # Windows
source .venv/bin/activate    # macOS/Linux

# Ensure IBM Quantum token is set (PowerShell)
$env:IBM_QUANTUM_TOKEN = "your-token-here"

# Run the superposition demo
python quantum_demo/examples/01_superposition.py
```

### Expected Output

The example now runs on **both** the simulator and real IBM hardware:

```
============================================================
  QUANTUM SUPERPOSITION DEMO
============================================================

Creating superposition circuit...

Circuit diagram:
----------------------------------------
     ┌───┐┌─┐
  q: ┤ H ├┤M├
     └───┘└╥┘
c: 1/══════╩═
           0
----------------------------------------

Checking IBM Quantum credentials...
  ✓ IBM Quantum connected!

────────────────────────────────────────────────────────────
📱 SIMULATOR RUN (baseline)
────────────────────────────────────────────────────────────
Running on local simulator (1024 shots)...

Simulator Results:
┌────────┬───────┬────────────┐
│ State  │ Count │ Percentage │
├────────┼───────┼────────────┤
│ |0⟩   │   471 │     46.0%  │
│ |1⟩   │   553 │     54.0%  │
└────────┴───────┴────────────┘

────────────────────────────────────────────────────────────
🔷 REAL HARDWARE RUN
────────────────────────────────────────────────────────────
Selected backend: ibm_fez
Submitting job to IBM Quantum (may take 1-5 minutes)...
Job ID: d5r5fc65v3os73f3t5eg
Waiting for results...

Hardware Results:
┌────────┬───────┬────────────┐
│ State  │ Count │ Percentage │
├────────┼───────┼────────────┤
│ |0⟩   │   516 │     50.4%  │
│ |1⟩   │   508 │     49.6%  │
└────────┴───────┴────────────┘

  🔷 You just ran on a REAL quantum computer!
============================================================
```

> **Note**: Hardware execution typically takes 1-5 minutes due to queue times. Results will vary slightly each run due to quantum randomness and hardware noise.

---

## Simulator vs Hardware: Understanding the Difference

```mermaid
flowchart LR
    subgraph Simulator["📱 Simulator"]
        S1["Perfect qubits"]
        S2["No noise"]
        S3["Instant results"]
        S4["Ideal theory"]
    end
    
    subgraph Hardware["🔷 Real Hardware"]
        H1["Physical qubits"]
        H2["Decoherence & noise"]
        H3["Queue times"]
        H4["Real physics!"]
    end
    
    style Simulator fill:#e3f2fd
    style Hardware fill:#e8f5e9
```

| Aspect | Simulator | Real Hardware |
|--------|-----------|---------------|
| **Speed** | Instant | 1-5 min queue |
| **Noise** | None | Gate errors, decoherence |
| **Results** | Ideal distribution | Slightly noisy |
| **Use Case** | Testing, development | Validation, research |

---

## Key Takeaways

| What We Test | What It Proves |
|--------------|----------------|
| H gate on \|0⟩ | Creates equal superposition |
| 1024 measurements | ~50% each outcome |
| Results are random | True quantum behavior |
| Simulator matches theory | Correct implementation |
| Hardware matches simulator | Real quantum computers work! |

---

## Further Reading

- [Qiskit Textbook: Single Qubit Gates](https://qiskit.org/learn/)
- [IBM Quantum Learning](https://learning.quantum.ibm.com/)
- [Wikipedia: Quantum Superposition](https://en.wikipedia.org/wiki/Quantum_superposition)

---

## Next Steps

Continue to the [Entanglement Tutorial](02_entanglement_tutorial.md) to see entanglement on real hardware — where the correlation might not be *perfect* due to noise, but the quantum signature is unmistakable!

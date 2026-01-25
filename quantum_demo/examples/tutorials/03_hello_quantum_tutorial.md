# 🔷 Hello Quantum Tutorial

> **Running on real quantum hardware — your first taste of actual quantum computing!**

This tutorial explains the `03_hello_quantum.py` example, which runs circuits on **real IBM quantum computers** in the cloud.

---

## What Are We Testing?

This example provides a comprehensive hardware demo that:

1. **Checks credentials** and lists all available backends
2. **Shows backend details** (qubits, queue status)
3. **Runs on both** simulator and real hardware with side-by-side comparison
4. **Explains the transpilation process** required for modern IBM hardware
5. **Analyzes error rates** to understand hardware noise

> **Note**: Examples 01 and 02 also run on real hardware! This example provides more detailed output and analysis.

---

## Simulator vs Real Hardware

```mermaid
flowchart TB
    subgraph Simulator["💻 Local Simulator"]
        S1["Perfect mathematical model"]
        S2["No noise or errors"]
        S3["Instant results"]
        S4["Results: exactly 50/50"]
    end
    
    subgraph Hardware["🔷 Real Hardware"]
        H1["Actual quantum processor"]
        H2["Has noise and errors"]
        H3["Queue wait time"]
        H4["Results: approximately 50/50"]
    end
    
    subgraph Comparison["Results Comparison"]
        C1["Simulator: {00: 512, 11: 512}"]
        C2["Hardware: {00: 480, 11: 485, 01: 18, 10: 17}"]
    end
    
    Simulator --> C1
    Hardware --> C2
```

---

## What Happens When You Run on Hardware?

```mermaid
sequenceDiagram
    participant You as Your Computer
    participant IBM as IBM Cloud
    participant QPU as Quantum Processor
    
    You->>IBM: Submit circuit
    Note over IBM: Add to queue
    IBM->>IBM: Compile for hardware
    Note over IBM: Transpilation
    IBM->>QPU: Execute on real qubits
    Note over QPU: Superconducting<br/>qubits at 15mK
    QPU->>IBM: Raw measurement data
    IBM->>You: Return results
    Note over You: Analyze and visualize
```

### The Journey of Your Circuit

```mermaid
flowchart LR
    subgraph Local["1. Your Computer"]
        A["Python code"]
        B["QuantumCircuit"]
    end
    
    subgraph Cloud["2. IBM Cloud"]
        C["Job queue"]
        D["Transpiler"]
    end
    
    subgraph Compile["3. Compilation"]
        E["Map to hardware topology"]
        F["Decompose gates"]
    end
    
    subgraph Execute["4. Execution"]
        G["Initialize qubits"]
        H["Apply gates"]
        I["Measure"]
    end
    
    subgraph Return["5. Results"]
        J["Raw counts"]
        K["Your analysis"]
    end
    
    A --> B --> C --> D --> E --> F --> G --> H --> I --> J --> K
```

---

## IBM Quantum Hardware

### Current Free-Tier Systems (2026)

| System | Qubits | Technology | Notes |
|--------|--------|------------|-------|
| **ibm_fez** | 156 | Heron | Most qubits |
| **ibm_torino** | 133 | Heron | Newer architecture |
| **ibm_marrakesh** | 156 | Heron | High performance |

> **Note**: Available backends change over time. The example automatically selects the least busy operational backend.

### What's Inside?

```mermaid
flowchart TB
    subgraph QPU["Quantum Processing Unit"]
        direction TB
        subgraph Chip["Superconducting Chip"]
            Q1["Qubit 0"]
            Q2["Qubit 1"]
            Q3["Qubit 2"]
            Q1 --- Q2
            Q2 --- Q3
        end
        
        subgraph Cooling["Dilution Refrigerator"]
            T1["Stage 1: 4K"]
            T2["Stage 2: 100mK"]
            T3["Stage 3: 15mK"]
            T1 --> T2 --> T3
        end
        
        subgraph Control["Control Electronics"]
            MW["Microwave pulses"]
            RO["Readout resonators"]
        end
    end
    
    style Q1 fill:#64b5f6
    style Q2 fill:#64b5f6
    style Q3 fill:#64b5f6
```

The qubits are **superconducting circuits** cooled to **15 millikelvin** — colder than outer space!

---

## Understanding Quantum Noise

```mermaid
flowchart TB
    subgraph Noise["Sources of Noise"]
        N1["🌡️ Thermal noise"]
        N2["⚡ Gate errors"]
        N3["📏 Measurement errors"]
        N4["⏱️ Decoherence"]
    end
    
    subgraph Effects["Effects on Results"]
        E1["Extra 01 and 10 states"]
        E2["Not exactly 50/50"]
        E3["Reduced fidelity"]
    end
    
    Noise --> Effects
```

### Types of Errors

| Error Type | Cause | Effect |
|------------|-------|--------|
| **Gate error** | Imperfect control pulses | Wrong state after gate |
| **Decoherence (T1)** | Energy loss to environment | \|1⟩ decays to \|0⟩ |
| **Decoherence (T2)** | Phase randomization | Superposition degrades |
| **Measurement error** | Readout resonator noise | Misread the qubit state |
| **Crosstalk** | Unwanted qubit interactions | Correlated errors |

### Ideal vs Real Results

```mermaid
xychart-beta
    title "Bell State: Simulator vs Hardware"
    x-axis ["00", "01", "10", "11"]
    y-axis "Probability %" 0 --> 60
    bar "Simulator" [50, 0, 0, 50]
    bar "Hardware" [47, 2, 2, 49]
```

---

## The Circuit We Run

We use the same Bell state circuit from the entanglement example:

```mermaid
flowchart LR
    subgraph Circuit["Bell State Circuit"]
        Q0["|0⟩"] --> H["H"]
        Q1["|0⟩"] --> I["—"]
        H --> CNOT["•"]
        I --> CNOT2["⊕"]
        CNOT --> M0["📏"]
        CNOT2 --> M1["📏"]
    end
```

### Why Bell State?

1. **Simple**: Only 2 gates (H + CNOT)
2. **Verifiable**: We know the expected outcome
3. **Sensitive**: Shows hardware noise clearly
4. **Useful**: Foundation for many quantum protocols

---

## Step-by-Step: The Quantum Logic

This is the same Bell state circuit from Example 2, but here we break down exactly what happens at each step — both mathematically and physically on the hardware.

### Step 1: Initial State |00⟩

Both qubits start in the ground state |0⟩:

$$|00\rangle = |0\rangle \otimes |0\rangle = \begin{pmatrix} 1 \\ 0 \\ 0 \\ 0 \end{pmatrix}$$

```mermaid
flowchart LR
    subgraph Initial["Initial State"]
        Q0["Qubit 0: |0⟩"]
        Q1["Qubit 1: |0⟩"]
        Combined["|00⟩ = (1, 0, 0, 0)ᵀ"]
    end
    
    style Combined fill:#e3f2fd
```

**On hardware**: The qubits are initialized by waiting for them to relax to their ground state (lowest energy).

### Step 2: Apply Hadamard to Qubit 0

The H gate puts qubit 0 into superposition:

$$H \otimes I |00\rangle = \frac{1}{\sqrt{2}}(|0\rangle + |1\rangle) \otimes |0\rangle = \frac{1}{\sqrt{2}}(|00\rangle + |10\rangle)$$

```mermaid
flowchart LR
    A["|00⟩"] -->|"H on q0"| B["(|00⟩ + |10⟩)/√2"]
    
    subgraph State["After Hadamard"]
        S1["50% chance: |00⟩"]
        S2["50% chance: |10⟩"]
    end
    
    B --> State
    
    style A fill:#e3f2fd
    style B fill:#c8e6c9
```

**On hardware**: A calibrated microwave pulse (~5 GHz) rotates qubit 0 by 90° on the Bloch sphere.

### Step 3: Apply CNOT (q0 → q1)

The CNOT gate flips qubit 1 when qubit 0 is |1⟩:

$$\text{CNOT}\frac{1}{\sqrt{2}}(|00\rangle + |10\rangle) = \frac{1}{\sqrt{2}}(|00\rangle + |11\rangle)$$

```mermaid
flowchart LR
    subgraph Before["Before CNOT"]
        B1["|00⟩ → stays |00⟩"]
        B2["|10⟩ → becomes |11⟩"]
    end
    
    subgraph After["After CNOT"]
        A1["(|00⟩ + |11⟩)/√2"]
        A2["= Bell State |Φ+⟩"]
    end
    
    Before --> After
    
    style After fill:#c8e6c9
```

| Input Term | Control (q0) | Action on Target (q1) | Output |
|------------|--------------|----------------------|--------|
| \|00⟩ | 0 | No flip | \|00⟩ |
| \|10⟩ | 1 | Flip! | \|11⟩ |

**On hardware**: A two-qubit cross-resonance pulse creates entanglement between physically connected qubits.

### Step 4: Measurement

Both qubits are measured, collapsing the superposition:

```mermaid
flowchart TB
    subgraph Superposition["Before Measurement"]
        S["(|00⟩ + |11⟩)/√2"]
    end
    
    subgraph Collapse["Measurement Collapses State"]
        M["📏 Measure both qubits"]
    end
    
    subgraph Results["Possible Outcomes"]
        R1["50%: Both collapse to |00⟩"]
        R2["50%: Both collapse to |11⟩"]
        R3["0%: |01⟩ or |10⟩ (never!)"]
    end
    
    Superposition --> Collapse --> Results
    
    style R3 fill:#ffcdd2
```

**On hardware**: Readout resonators probe each qubit's state. The measurement takes ~1μs per qubit.

### Complete State Evolution

```mermaid
flowchart LR
    S1["|00⟩"] -->|"H ⊗ I"| S2["(|00⟩+|10⟩)/√2"]
    S2 -->|"CNOT"| S3["(|00⟩+|11⟩)/√2"]
    S3 -->|"Measure"| S4["00 or 11"]
    
    style S1 fill:#e3f2fd
    style S2 fill:#fff9c4
    style S3 fill:#c8e6c9
    style S4 fill:#f3e5f5
```

| Step | Gate | State | Description |
|------|------|-------|-------------|
| 0 | — | \|00⟩ | Both qubits in ground state |
| 1 | H | (|00⟩+|10⟩)/√2 | Qubit 0 in superposition |
| 2 | CNOT | (|00⟩+|11⟩)/√2 | Qubits entangled! |
| 3 | Measure | 00 or 11 | Correlated collapse |

---

## Why Transpilation is Required

Modern IBM hardware doesn't directly support H and CNOT gates! They must be **transpiled** to native gates.

```mermaid
flowchart LR
    subgraph Your["Your Circuit"]
        H["H gate"]
        CX["CNOT"]
    end
    
    subgraph Native["Hardware Native Gates"]
        SX["√X (SX)"]
        RZ["RZ(θ)"]
        ECR["ECR (entangling)"]
    end
    
    subgraph Transpiled["Transpiled Circuit"]
        T1["RZ(-π/2)"]
        T2["SX"]
        T3["RZ(π/2)"]
        T4["ECR"]
        T5["...more gates"]
    end
    
    Your -->|"Transpiler"| Transpiled
    Native -.->|"uses"| Transpiled
```

The transpiler:
1. **Decomposes** abstract gates (H, CNOT) into hardware-native gates
2. **Maps** logical qubits to physical qubits on the chip
3. **Routes** around connectivity constraints (not all qubits are connected)
4. **Optimizes** to minimize total gate count

---

## Prerequisites: IBM Quantum Account

```mermaid
flowchart TD
    subgraph Setup["Setup Steps"]
        A["1. Create IBM Quantum account"]
        B["2. Get API token"]
        C["3. Set environment variable"]
        D["4. Run example"]
    end
    
    A --> B --> C --> D
    
    click A "https://quantum.cloud.ibm.com/"
```

### Setting Your Token

**Windows PowerShell:**
```powershell
$env:IBM_QUANTUM_TOKEN = "your-token-here"
```

**macOS/Linux:**
```bash
export IBM_QUANTUM_TOKEN="your-token-here"
```

### Verify Connection

```bash
python quantum_demo/examples/00_setup_environment.py
```

---

## What the Code Does

```mermaid
flowchart TD
    subgraph Code["Program Flow"]
        A["Check credentials"] --> B{"Valid?"}
        B -->|No| C["Show error & exit"]
        B -->|Yes| D["Run on simulator"]
        D --> E["Show simulator results"]
        E --> F["Connect to IBM Quantum"]
        F --> G["Select least busy backend"]
        G --> H["Submit job to queue"]
        H --> I["Wait for results"]
        I --> J["Compare sim vs hardware"]
        J --> K["Show visualization"]
    end
```

### Code Walkthrough

```python
# Create the circuit
circuit = QuantumCircuit(2, 2, name="Hello Quantum")
circuit.h(0)
circuit.cx(0, 1)
circuit.measure([0, 1], [0, 1])

# Run on simulator first (for comparison)
sim_counts = run_circuit(circuit, use_simulator=True)

# Connect to IBM Quantum
from qiskit_ibm_runtime import QiskitRuntimeService, SamplerV2
from qiskit.transpiler.preset_passmanagers import generate_preset_pass_manager

service = get_quantum_service()
backend = service.least_busy(operational=True, simulator=False)

# CRITICAL: Transpile circuit for the target hardware
# This converts abstract gates to the hardware's native gate set
pm = generate_preset_pass_manager(backend=backend, optimization_level=1)
transpiled = pm.run(circuit)

# Run on real hardware using SamplerV2
sampler = SamplerV2(backend)
job = sampler.run([transpiled], shots=1024)
result = job.result()
hw_counts = result[0].data.c.get_counts()

# Compare results
plot_comparison([sim_counts, hw_counts], labels=['Simulator', 'Hardware'])
```

> **Important**: Since March 2024, IBM Quantum requires circuits to be transpiled before execution. The `generate_preset_pass_manager` handles this automatically.

---

## Queue Times and Job Status

```mermaid
stateDiagram-v2
    [*] --> QUEUED: Submit job
    QUEUED --> RUNNING: Your turn
    RUNNING --> COMPLETED: Success
    RUNNING --> FAILED: Error
    COMPLETED --> [*]
    FAILED --> [*]
```

### Typical Wait Times

| Time of Day | Queue Time |
|-------------|------------|
| US business hours | 5-15 minutes |
| US night / Weekend | 1-5 minutes |
| System maintenance | Unavailable |

---

## Running the Example

```bash
# Make sure environment is activated
.venv\Scripts\Activate.ps1  # Windows

# Verify IBM credentials are set
$env:IBM_QUANTUM_TOKEN

# Run hello quantum
python quantum_demo/examples/03_hello_quantum.py
```

### Expected Output

```
============================================================
  HELLO QUANTUM - Real Hardware Demo
============================================================

Checking IBM Quantum credentials...
----------------------------------------
  ✓ Environment variable IBM_QUANTUM_TOKEN is set
  ○ No saved credentials
  ✓ Connection successful!
    Available backends: 3

Available IBM Quantum backends:
----------------------------------------
  ibm_fez              | 156 qubits | Queue: 0
  ibm_torino           | 133 qubits | Queue: 0
  ibm_marrakesh        | 156 qubits | Queue: 0

Creating circuit...

     ┌───┐     ┌─┐
q_0: ┤ H ├──■──┤M├───
     └───┘┌─┴─┐└╥┘┌─┐
q_1: ─────┤ X ├─╫─┤M├
          └───┘ ║ └╥┘
c: 2/═══════════╩══╩═
                0  1

============================================================
  RUNNING ON SIMULATOR (baseline)
============================================================

Simulator Results:
┌────────┬───────┬────────────┐
│ State  │ Count │ Percentage │
├────────┼───────┼────────────┤
│ |00⟩  │   522 │     51.0%  │
│ |11⟩  │   502 │     49.0%  │
└────────┴───────┴────────────┘

============================================================
  RUNNING ON REAL QUANTUM HARDWARE
============================================================

Selecting least busy backend...
  Selected: ibm_fez
  Qubits: 156
  Queue: 0 pending jobs

Transpiling circuit for ibm_fez...
Submitting job (1024 shots)...
  This may take several minutes...
  Job ID: d5r5p99dgvjs73ddksu0

✓ Job completed!

Hardware Results:
┌────────┬───────┬────────────┐
│ State  │ Count │ Percentage │
├────────┼───────┼────────────┤
│ |00⟩  │   493 │     48.1%  │
│ |01⟩  │    29 │      2.8%  │
│ |10⟩  │    42 │      4.1%  │
│ |11⟩  │   460 │     44.9%  │
└────────┴───────┴────────────┘

============================================================
  ANALYSIS
============================================================

Comparison:
----------------------------------------
  Simulator error rate: 0.0%
  Hardware error rate:  6.9%

  Note: Hardware errors are expected!
  Real quantum computers are noisy devices.
  Error rates of 1-10% are typical for current hardware.
```

---

## Understanding Your Results

```mermaid
flowchart TB
    subgraph Analysis["Analyzing Hardware Results"]
        A["{'00': 493, '11': 460, '01': 29, '10': 42}"]
        
        B["Correlated: 493 + 460 = 953"]
        C["Uncorrelated: 29 + 42 = 71"]
        D["Fidelity: 953/1024 = 93.1%"]
        
        A --> B
        A --> C
        B --> D
        C --> D
    end
```

### What the Numbers Mean

| Outcome | Count | Meaning |
|---------|-------|---------|
| 00 + 11 | 953 | Correct entanglement behavior |
| 01 + 10 | 71 | Hardware errors |
| Fidelity | 93.1% | Quality of the result |

A fidelity above 90% is **good** for free-tier hardware! Error rates of 5-10% are typical and vary by:
- Backend calibration state
- Specific qubits used
- Time of day (thermal fluctuations)

---

## Common Issues

```mermaid
flowchart TD
    subgraph Issues["Troubleshooting"]
        I1["No credentials"] --> S1["Set IBM_QUANTUM_TOKEN"]
        I2["Long queue"] --> S2["Try different time"]
        I3["Job failed"] --> S3["Retry or try different backend"]
        I4["Low fidelity"] --> S4["Normal for real hardware"]
    end
```

### Error Messages

| Error | Cause | Solution |
|-------|-------|----------|
| `AccountNotFoundError` | Token not set | Set `IBM_QUANTUM_TOKEN` |
| `IBMNotAuthorizedError` | Invalid token | Regenerate token |
| `No backends available` | Maintenance | Wait and retry |
| `Job failed` | Hardware issue | Retry |

---

## Key Takeaways

| What We Test | What It Proves |
|--------------|----------------|
| Connect to IBM | Credentials work |
| Run on real QPU | Actual quantum computing! |
| See noise | Real hardware is imperfect |
| Compare sim/hw | Understand the difference |

---

## The Bigger Picture

```mermaid
timeline
    title Your Quantum Computing Journey
    Today : Run on real hardware ✓
    Next : Explore more algorithms
    Then : Quantum error correction
    Future : Fault-tolerant quantum computing
```

You've just run code on a **real quantum computer** — one of only a few thousand people who can say that!

---

## Further Reading

- [IBM Quantum Platform](https://quantum.cloud.ibm.com/)
- [IBM Quantum Learning](https://learning.quantum.ibm.com/)
- [Qiskit Runtime Documentation](https://qiskit.org/ecosystem/ibm-runtime/)

---

## What's Next?

Now that you've mastered the basics:

1. **Review**: Go back to [01_superposition](01_superposition_tutorial.md) and [02_entanglement](02_entanglement_tutorial.md) — they also run on real hardware!
2. **Experiment**: Modify the circuits and see what happens
3. **Learn**: Explore the [Qiskit Textbook](https://qiskit.org/learn/) and [IBM Quantum Learning](https://learning.quantum.ibm.com/)
4. **Build**: Create your own quantum algorithms
5. **Explore**: Try error mitigation techniques to improve fidelity

---

**Congratulations! You've run quantum circuits on a real quantum computer! 🎉**

You're now part of a small group of people who have directly interacted with quantum hardware.

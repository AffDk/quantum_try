# 🔮 Quantum Computing Demo

> **Learn quantum computing by running code on real quantum hardware — for free!**

This project is a beginner-friendly tutorial that takes you from zero to executing quantum circuits on IBM's quantum computers. No prior quantum physics knowledge required.

---

## 🎯 What You'll Learn

| Concept | Example | What You'll See |
|---------|---------|-----------------|
| **Superposition** | A qubit in two states at once | ~50/50 measurement outcomes |
| **Entanglement** | Two qubits that are correlated | Both qubits always match |
| **Measurement** | Observing quantum states | Probabilistic results |
| **Real Hardware** | Actual quantum computer | Results from IBM Quantum |

---

## ⚡ Quick Start (5 Minutes)

### 1. Install uv (fast Python package manager)

```bash
# Windows
pip install uv

# macOS/Linux
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### 2. Clone and Set Up

```bash
git clone https://github.com/AffDk/quantum_try.git
cd quantum_try
uv venv
```

### 3. Activate Environment

```bash
# Windows PowerShell
.venv\Scripts\Activate.ps1

# macOS/Linux
source .venv/bin/activate
```

### 4. Install Dependencies

```bash
uv pip install -e ".[dev]"
```

### 5. Run Your First Quantum Circuit!

```bash
python quantum_demo/examples/01_superposition.py
```

🎉 You just simulated a quantum computer!

---

## 🔷 Run on Real Quantum Hardware

To run on actual quantum hardware (free!):

1. **Create IBM Quantum account** at [quantum.cloud.ibm.com](https://quantum.cloud.ibm.com/)
2. **Get your API token** from your account settings
3. **Set environment variable**:
   ```bash
   # Windows PowerShell
   $env:IBM_QUANTUM_TOKEN = "your-token-here"
   
   # macOS/Linux
   export IBM_QUANTUM_TOKEN="your-token-here"
   ```
4. **Run the demo**:
   ```bash
   python quantum_demo/examples/03_hello_quantum.py
   ```

📖 **Detailed instructions**: See [specs/001-quantum-demo/quickstart.md](specs/001-quantum-demo/quickstart.md)

---

## 📁 Project Structure

```
quantum_demo/
├── examples/
│   ├── 01_superposition.py    # Learn about superposition
│   ├── 02_entanglement.py     # Learn about entanglement
│   └── 03_hello_quantum.py    # Run on real hardware
├── utils/
│   ├── backends.py            # Simulator/hardware selection
│   ├── visualization.py       # Result plotting
│   └── credentials.py         # IBM Quantum authentication
└── concepts/
    ├── qubit.py               # Qubit basics
    ├── gates.py               # Quantum gates
    └── circuit.py             # Circuit building

tests/                         # Unit tests
docs/
├── glossary.md               # Quantum terminology
└── ibm_quantum_setup.md      # Detailed setup guide
```

---

## 📚 Quantum Computing Crash Course

### What is a Qubit?

A classical bit is either 0 or 1. A **qubit** can be:
- |0⟩ (like classical 0)
- |1⟩ (like classical 1)  
- **Both at the same time!** (superposition)

```python
# Put a qubit in superposition
circuit = QuantumCircuit(1, 1)
circuit.h(0)  # Hadamard gate creates superposition
```

### What is Superposition?

When a qubit is in superposition, it's in **both states simultaneously**. When you measure it, it "collapses" to either |0⟩ or |1⟩ with equal probability.

```
Before measurement: α|0⟩ + β|1⟩ (both!)
After measurement:  |0⟩ OR |1⟩ (one or the other)
```

### What is Entanglement?

Two qubits can be **entangled** — their states become correlated. Measuring one instantly determines the other, no matter how far apart they are!

```python
# Create entangled qubits (Bell state)
circuit = QuantumCircuit(2, 2)
circuit.h(0)        # Superposition on qubit 0
circuit.cx(0, 1)    # Entangle qubit 0 and 1
```

**Result**: Both qubits always measure to the same value (both |00⟩ or both |11⟩).

---

## 🧪 Running Tests

```bash
pytest
```

All tests run locally and don't require an IBM Quantum account.

---

## 📖 Documentation

| Document | Description |
|----------|-------------|
| [Quickstart Guide](specs/001-quantum-demo/quickstart.md) | Step-by-step setup instructions |
| [Glossary](docs/glossary.md) | Quantum computing terminology |
| [Data Model](specs/001-quantum-demo/data-model.md) | Quantum entities explained |
| [API Patterns](specs/001-quantum-demo/contracts/qiskit-patterns.md) | Qiskit usage patterns |
| [Research Notes](specs/001-quantum-demo/research.md) | Technology decisions |

---

## 🛠️ Technology Stack

| Component | Technology | Purpose |
|-----------|------------|---------|
| Language | Python 3.10+ | Primary language |
| Quantum SDK | Qiskit | Circuit building and simulation |
| Hardware Access | qiskit-ibm-runtime | IBM Quantum cloud access |
| Visualization | matplotlib | Result histograms |
| Package Manager | uv | Fast dependency management |
| Testing | pytest | Unit tests |

---

## 🤔 FAQ

**Q: Is this really free?**  
A: Yes! IBM Quantum's Open Plan is free and includes access to real quantum hardware.

**Q: How long does it take to run on real hardware?**  
A: Usually 1-5 minutes due to queue times. Free tier users share access.

**Q: Why aren't my results exactly 50/50?**  
A: Real quantum computers have noise and errors. This is normal and actually interesting!

**Q: Can I run this offline?**  
A: The simulator examples work offline. Only the real hardware example needs internet.

---

## 📜 License

MIT License — feel free to use this for learning!

---

## 🙏 Acknowledgments

- [IBM Quantum](https://quantum.ibm.com/) for free hardware access
- [Qiskit](https://qiskit.org/) for the excellent SDK
- The quantum computing community for making this field accessible

---

**Happy quantum computing! 🚀**

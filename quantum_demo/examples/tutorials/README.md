# 📚 Quantum Computing Tutorials

Welcome to the tutorial series! These guides provide in-depth explanations of each example with visualizations and mathematical background.

---

## Tutorial Index

| # | Tutorial | Concept | Difficulty |
|---|----------|---------|------------|
| 0 | [Environment Setup](00_setup_tutorial.md) | Prerequisites & verification | ⭐ Easy |
| 1 | [Superposition](01_superposition_tutorial.md) | Hadamard gate, quantum randomness | ⭐ Easy |
| 2 | [Entanglement](02_entanglement_tutorial.md) | Bell states, CNOT gate, correlations | ⭐⭐ Medium |
| 3 | [Hello Quantum](03_hello_quantum_tutorial.md) | Real hardware, noise, IBM Quantum | ⭐⭐ Medium |

---

## Learning Path

```mermaid
flowchart LR
    subgraph Basics["Phase 1: Basics"]
        A["00: Setup"] --> B["01: Superposition"]
    end
    
    subgraph Intermediate["Phase 2: Multi-Qubit"]
        B --> C["02: Entanglement"]
    end
    
    subgraph Advanced["Phase 3: Real Hardware"]
        C --> D["03: Hello Quantum"]
    end
    
    style A fill:#e1f5fe
    style B fill:#c8e6c9
    style C fill:#fff9c4
    style D fill:#ffccbc
```

---

## Prerequisites

Before starting the tutorials:

1. ✅ Python 3.10+ installed
2. ✅ Virtual environment created and activated
3. ✅ Dependencies installed (`uv pip install -e ".[dev]"`)
4. ✅ Run `00_setup_environment.py` to verify

For IBM Quantum access (Tutorial 3):
- ✅ IBM Quantum account created
- ✅ `IBM_QUANTUM_TOKEN` environment variable set

---

## Visualization Note

These tutorials use **Mermaid diagrams** for visualization. They render automatically in:
- GitHub
- VS Code (with Mermaid extension)
- Many Markdown viewers

If diagrams don't render, install a Mermaid-compatible viewer or view on GitHub.

---

## Quick Links

- [Main README](../../../README.md)
- [Glossary](../../../docs/glossary.md)
- [IBM Quantum Setup Guide](../../../docs/ibm_quantum_setup.md)
- [API Patterns](../../../specs/001-quantum-demo/contracts/qiskit-patterns.md)

---

**Happy learning! 🎓**

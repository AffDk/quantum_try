"""
Quantum Demo - A beginner-friendly quantum computing tutorial.

This package provides educational examples demonstrating quantum computing
concepts using IBM Quantum's free tier hardware.

Modules:
    examples: Runnable quantum circuit examples (superposition, entanglement, hardware)
    utils: Backend selection, visualization, and credential handling
    concepts: Educational modules explaining qubits, gates, and circuits
"""

__version__ = "0.1.0"
__author__ = "Quantum Demo Team"

# Convenient imports for users
from quantum_demo.utils.backends import get_backend, run_circuit
from quantum_demo.utils.visualization import plot_results
from quantum_demo.utils.credentials import get_quantum_service

__all__ = [
    "get_backend",
    "run_circuit", 
    "plot_results",
    "get_quantum_service",
    "__version__",
]

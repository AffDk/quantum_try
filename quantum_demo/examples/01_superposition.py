#!/usr/bin/env python
"""
01_superposition.py - Demonstrating Quantum Superposition

This example demonstrates one of the most fundamental concepts in quantum
computing: SUPERPOSITION.

Part of User Story 2 (P2): Local Simulation
"As a developer, I want to run quantum circuits on a local simulator
so that I can learn without needing cloud access."

What is Superposition?
─────────────────────────────────────────────────────────────────────────
Classical bits are either 0 OR 1.
Quantum bits (qubits) can be in a state that is BOTH 0 AND 1 simultaneously!

This is not "we don't know which one" - it's genuinely both until measured.

The Math:
    |ψ⟩ = α|0⟩ + β|1⟩
    
    Where |α|² = probability of measuring 0
          |β|² = probability of measuring 1
    
For the |+⟩ state (equal superposition):
    |+⟩ = (|0⟩ + |1⟩) / √2
    
    This gives 50% probability for 0 and 50% for 1.

The Hadamard Gate (H):
    The Hadamard gate creates superposition from a basis state:
    H|0⟩ = |+⟩ = (|0⟩ + |1⟩) / √2
    H|1⟩ = |−⟩ = (|0⟩ − |1⟩) / √2

Usage:
    python quantum_demo/examples/01_superposition.py

Expected Output:
    A histogram showing approximately 50% |0⟩ and 50% |1⟩ measurements.
"""

from qiskit import QuantumCircuit
from quantum_demo.utils.backends import run_circuit, get_simulator
from quantum_demo.utils.visualization import plot_results, display_counts_table


def create_superposition_circuit() -> QuantumCircuit:
    """
    Create a circuit that demonstrates quantum superposition.
    
    This circuit:
    1. Starts with a qubit in |0⟩ state
    2. Applies a Hadamard gate to create superposition
    3. Measures the qubit
    
    Returns:
        QuantumCircuit: The superposition demonstration circuit
    """
    # Create a quantum circuit with 1 qubit and 1 classical bit
    circuit = QuantumCircuit(1, 1, name="Superposition Demo")
    
    # Step 1: Qubit starts in |0⟩ (this is automatic in Qiskit)
    # No operation needed - just documenting the initial state
    
    # Step 2: Apply Hadamard gate to create superposition
    # H|0⟩ = (|0⟩ + |1⟩) / √2
    circuit.h(0)
    
    # Step 3: Measure the qubit
    # This collapses the superposition to either 0 or 1
    circuit.measure(0, 0)
    
    return circuit


def run_demo():
    """Run the superposition demonstration."""
    print("=" * 60)
    print("  QUANTUM SUPERPOSITION DEMO")
    print("=" * 60)
    print()
    
    # Create the circuit
    print("Creating superposition circuit...")
    circuit = create_superposition_circuit()
    
    # Display the circuit
    print("\nCircuit diagram:")
    print("-" * 40)
    print(circuit)
    print("-" * 40)
    print()
    
    # Explain what we're doing
    print("What this circuit does:")
    print("  1. Start with qubit in |0⟩ state")
    print("  2. Apply Hadamard gate (H) → creates |+⟩ = (|0⟩ + |1⟩)/√2")
    print("  3. Measure the qubit → collapses to 0 or 1")
    print()
    
    # Run on simulator
    print("Running on local simulator (1024 shots)...")
    counts = run_circuit(circuit, shots=1024, use_simulator=True)
    
    # Display results
    print("\nMeasurement Results:")
    print("-" * 40)
    print(display_counts_table(counts))
    print()
    
    # Analysis
    total = sum(counts.values())
    prob_0 = counts.get('0', 0) / total
    prob_1 = counts.get('1', 0) / total
    
    print("Analysis:")
    print(f"  Probability of |0⟩: {prob_0:.1%}")
    print(f"  Probability of |1⟩: {prob_1:.1%}")
    print(f"  Expected: ~50% each (due to superposition)")
    print()
    
    # Key insight
    print("KEY INSIGHT:")
    print("-" * 40)
    print("  Before measurement, the qubit was in BOTH states!")
    print("  The Hadamard gate created a 'quantum coin' that")
    print("  only decides heads or tails when we look at it.")
    print()
    print("  Unlike a classical random number generator (which")
    print("  uses deterministic algorithms), quantum superposition")
    print("  produces TRUE randomness from the laws of physics.")
    print("=" * 60)
    
    # Show visualization
    print("\nGenerating histogram visualization...")
    fig = plot_results(
        counts, 
        title="Superposition: Hadamard Gate on |0⟩",
        show_percentages=True
    )
    
    # Try to display
    try:
        import matplotlib.pyplot as plt
        plt.show()
    except Exception:
        print("(Visualization requires a display. Run in a GUI environment.)")


def explain_hadamard():
    """Print explanation of the Hadamard gate."""
    print("""
╔══════════════════════════════════════════════════════════════════╗
║                    THE HADAMARD GATE (H)                         ║
╠══════════════════════════════════════════════════════════════════╣
║                                                                   ║
║  The Hadamard gate is the 'superposition generator'.            ║
║                                                                   ║
║  Effect on basis states:                                         ║
║    H|0⟩ = (|0⟩ + |1⟩) / √2  →  Equal superposition (|+⟩)       ║
║    H|1⟩ = (|0⟩ − |1⟩) / √2  →  Equal superposition (|−⟩)       ║
║                                                                   ║
║  Matrix representation:                                          ║
║         ┌              ┐                                         ║
║    H = │  1/√2   1/√2  │                                        ║
║         │  1/√2  -1/√2  │                                        ║
║         └              ┘                                         ║
║                                                                   ║
║  Key properties:                                                 ║
║  • H² = I (applying H twice returns to original state)          ║
║  • H is its own inverse (H† = H)                                 ║
║  • H is one of the most used gates in quantum computing         ║
║                                                                   ║
║  Applications:                                                   ║
║  • Creating superposition (quantum parallelism)                  ║
║  • Quantum random number generation                              ║
║  • Basis for many quantum algorithms                             ║
║                                                                   ║
╚══════════════════════════════════════════════════════════════════╝
""")


if __name__ == "__main__":
    explain_hadamard()
    run_demo()

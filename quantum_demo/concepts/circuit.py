"""
Quantum Circuit Building Utilities.

This module provides educational utilities for building and understanding
quantum circuits, bridging conceptual understanding with Qiskit usage.

Example:
    >>> from quantum_demo.concepts.circuit import create_bell_state_circuit
    >>> qc = create_bell_state_circuit()
    >>> print(qc)
"""

from typing import List, Optional
from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister


def create_empty_circuit(
    num_qubits: int,
    num_classical_bits: Optional[int] = None,
    name: str = "circuit"
) -> QuantumCircuit:
    """
    Create an empty quantum circuit.
    
    Args:
        num_qubits: Number of qubits
        num_classical_bits: Number of classical bits (defaults to num_qubits)
        name: Optional circuit name
        
    Returns:
        QuantumCircuit: Empty circuit ready for gates
        
    Example:
        >>> qc = create_empty_circuit(2)
        >>> qc.h(0)  # Add Hadamard
        >>> qc.cx(0, 1)  # Add CNOT
    """
    if num_classical_bits is None:
        num_classical_bits = num_qubits
    
    return QuantumCircuit(num_qubits, num_classical_bits, name=name)


def create_superposition_circuit(num_qubits: int = 1) -> QuantumCircuit:
    """
    Create a circuit that puts all qubits into superposition.
    
    This demonstrates the Hadamard gate - the most fundamental way
    to create quantum superposition.
    
    Args:
        num_qubits: Number of qubits to put in superposition
        
    Returns:
        QuantumCircuit: Circuit with H gates and measurements
        
    Note:
        After running this circuit, each qubit has 50% probability
        of being measured as 0 or 1.
        
    Example:
        >>> qc = create_superposition_circuit(2)
        >>> # Results will be: '00', '01', '10', '11' each ~25%
    """
    qc = QuantumCircuit(num_qubits, num_qubits, name="superposition")
    
    # Apply Hadamard to each qubit
    for i in range(num_qubits):
        qc.h(i)
    
    # Measure all qubits
    qc.measure(range(num_qubits), range(num_qubits))
    
    return qc


def create_bell_state_circuit(state: str = "phi+") -> QuantumCircuit:
    """
    Create a Bell state circuit (maximally entangled pair).
    
    Bell states are the simplest examples of quantum entanglement.
    Two qubits become correlated in a way that has no classical analog.
    
    Args:
        state: Which Bell state to create:
            - "phi+" (default): (|00⟩ + |11⟩)/√2
            - "phi-": (|00⟩ - |11⟩)/√2
            - "psi+": (|01⟩ + |10⟩)/√2
            - "psi-": (|01⟩ - |10⟩)/√2
            
    Returns:
        QuantumCircuit: Bell state preparation circuit with measurements
        
    Note:
        When you measure a Bell state, you ALWAYS get correlated results:
        - |Φ+⟩ and |Φ-⟩: Both qubits are the same (00 or 11)
        - |Ψ+⟩ and |Ψ-⟩: Qubits are opposite (01 or 10)
        
    Example:
        >>> qc = create_bell_state_circuit("phi+")
        >>> # Results: '00' ~50%, '11' ~50% (never 01 or 10!)
    """
    qc = QuantumCircuit(2, 2, name=f"bell_{state}")
    
    # Create |Φ+⟩ base circuit
    qc.h(0)       # Put first qubit in superposition
    qc.cx(0, 1)   # Entangle with second qubit
    
    # Modify for different Bell states
    if state == "phi-":
        qc.z(0)  # Add phase flip
    elif state == "psi+":
        qc.x(1)  # Flip second qubit
    elif state == "psi-":
        qc.z(0)
        qc.x(1)
    
    # Measure both qubits
    qc.measure([0, 1], [0, 1])
    
    return qc


def create_ghz_circuit(num_qubits: int = 3) -> QuantumCircuit:
    """
    Create a GHZ (Greenberger-Horne-Zeilinger) state circuit.
    
    GHZ states extend Bell states to multiple qubits. The state is:
    (|00...0⟩ + |11...1⟩) / √2
    
    Args:
        num_qubits: Number of qubits (minimum 3)
        
    Returns:
        QuantumCircuit: GHZ state preparation circuit
        
    Note:
        All qubits are perfectly correlated - you'll measure either
        all 0s or all 1s, nothing in between!
    """
    if num_qubits < 2:
        raise ValueError("GHZ state requires at least 2 qubits")
    
    qc = QuantumCircuit(num_qubits, num_qubits, name=f"ghz_{num_qubits}")
    
    # Hadamard on first qubit
    qc.h(0)
    
    # Cascade of CNOTs to entangle all qubits
    for i in range(num_qubits - 1):
        qc.cx(i, i + 1)
    
    # Measure all
    qc.measure(range(num_qubits), range(num_qubits))
    
    return qc


def create_quantum_coin_flip() -> QuantumCircuit:
    """
    Create a quantum random number generator (single bit).
    
    This is the simplest practical quantum circuit - it generates
    a truly random 0 or 1 using quantum superposition.
    
    Returns:
        QuantumCircuit: Coin flip circuit
        
    Note:
        Unlike classical random number generators, quantum randomness
        is TRULY random, not pseudo-random!
    """
    qc = QuantumCircuit(1, 1, name="coin_flip")
    qc.h(0)  # Superposition
    qc.measure(0, 0)
    return qc


def add_barrier(circuit: QuantumCircuit) -> QuantumCircuit:
    """
    Add a visual barrier to separate circuit sections.
    
    Barriers don't affect the quantum state but help with:
    - Circuit visualization
    - Preventing optimization across sections
    
    Args:
        circuit: Circuit to add barrier to
        
    Returns:
        QuantumCircuit: Same circuit with barrier added
    """
    circuit.barrier()
    return circuit


def explain_circuit(circuit: QuantumCircuit) -> str:
    """
    Generate an educational explanation of a quantum circuit.
    
    Args:
        circuit: Circuit to explain
        
    Returns:
        str: Explanation text
    """
    lines = [
        f"Circuit: {circuit.name}",
        f"Qubits: {circuit.num_qubits}",
        f"Classical bits: {circuit.num_clbits}",
        f"Depth: {circuit.depth()}",
        f"Gate count: {sum(circuit.count_ops().values())}",
        "",
        "Gates used:"
    ]
    
    for gate, count in circuit.count_ops().items():
        lines.append(f"  - {gate}: {count}")
    
    lines.extend([
        "",
        "Circuit diagram:",
        str(circuit)
    ])
    
    return "\n".join(lines)


def explain_circuits() -> str:
    """Get an educational overview of quantum circuits."""
    return """
╔══════════════════════════════════════════════════════════════════╗
║                     QUANTUM CIRCUITS                              ║
╠══════════════════════════════════════════════════════════════════╣
║                                                                   ║
║  A quantum circuit is a sequence of quantum gates applied to     ║
║  qubits, followed by measurement.                                 ║
║                                                                   ║
║  CIRCUIT STRUCTURE:                                              ║
║  ┌─────────────────────────────────────────────────────────┐     ║
║  │                                                          │     ║
║  │  q_0: ──[H]──●────── ═╤═                                │     ║
║  │              │         ║                                 │     ║
║  │  q_1: ──────[X]───── ═╧═                                │     ║
║  │                                                          │     ║
║  │  c_0: ════════════════╩═                                │     ║
║  │  c_1: ════════════════╩═                                │     ║
║  │                                                          │     ║
║  └─────────────────────────────────────────────────────────┘     ║
║                                                                   ║
║  READING LEFT TO RIGHT:                                          ║
║  1. Start with qubits in |0⟩ state                               ║
║  2. Apply gates (H, X, CNOT, etc.)                               ║
║  3. Measure qubits (╤ symbol)                                    ║
║  4. Store results in classical bits (double lines)               ║
║                                                                   ║
║  KEY CONCEPTS:                                                   ║
║  • Qubits start in |0⟩ by default                                ║
║  • Gates transform qubit states                                   ║
║  • Measurement collapses superposition                            ║
║  • Classical bits store measurement results                       ║
║                                                                   ║
╚══════════════════════════════════════════════════════════════════╝
"""


# Common circuit templates for educational use
CIRCUIT_TEMPLATES = {
    "superposition": {
        "name": "Superposition Demo",
        "description": "Put a qubit in superposition using Hadamard gate",
        "creator": create_superposition_circuit,
        "expected_output": "50% |0⟩, 50% |1⟩"
    },
    "bell": {
        "name": "Bell State (Entanglement)",
        "description": "Create maximally entangled qubit pair",
        "creator": lambda: create_bell_state_circuit("phi+"),
        "expected_output": "50% |00⟩, 50% |11⟩ (always correlated!)"
    },
    "ghz": {
        "name": "GHZ State",
        "description": "Create 3-qubit entanglement",
        "creator": lambda: create_ghz_circuit(3),
        "expected_output": "50% |000⟩, 50% |111⟩"
    },
    "coin": {
        "name": "Quantum Coin Flip",
        "description": "True quantum random number generator",
        "creator": create_quantum_coin_flip,
        "expected_output": "50% 0, 50% 1 (truly random!)"
    }
}


if __name__ == "__main__":
    print(explain_circuits())
    
    print("\n--- Circuit Examples ---\n")
    
    # Create and show Bell state circuit
    print("Bell State Circuit:")
    bell_circuit = create_bell_state_circuit()
    print(bell_circuit)
    print("\nCircuit explanation:")
    print(explain_circuit(bell_circuit))
    
    print("\n" + "="*50 + "\n")
    
    # Create and show superposition circuit
    print("Superposition Circuit (2 qubits):")
    super_circuit = create_superposition_circuit(2)
    print(super_circuit)

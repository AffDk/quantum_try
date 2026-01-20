"""
Quantum Gates - Operations on Qubits.

This module provides an educational overview of quantum gates,
which are the building blocks of quantum circuits.

Key Concepts:
    - Gates are unitary operations (reversible)
    - Single-qubit gates: H, X, Y, Z, S, T, Rx, Ry, Rz
    - Multi-qubit gates: CNOT, CZ, SWAP, Toffoli

Example:
    >>> from quantum_demo.concepts.gates import HADAMARD, PAULI_X
    >>> print(f"Hadamard matrix:\\n{HADAMARD}")
"""

import numpy as np
from typing import Callable


# =============================================================================
# Single-Qubit Gates (2x2 matrices)
# =============================================================================

# Identity Gate - does nothing
IDENTITY = np.array([
    [1, 0],
    [0, 1]
], dtype=complex)

# Pauli-X Gate (NOT gate, bit flip)
# X|0⟩ = |1⟩, X|1⟩ = |0⟩
PAULI_X = np.array([
    [0, 1],
    [1, 0]
], dtype=complex)

# Pauli-Y Gate
# Y|0⟩ = i|1⟩, Y|1⟩ = -i|0⟩
PAULI_Y = np.array([
    [0, -1j],
    [1j, 0]
], dtype=complex)

# Pauli-Z Gate (phase flip)
# Z|0⟩ = |0⟩, Z|1⟩ = -|1⟩
PAULI_Z = np.array([
    [1, 0],
    [0, -1]
], dtype=complex)

# Hadamard Gate (creates superposition)
# H|0⟩ = (|0⟩ + |1⟩)/√2 = |+⟩
# H|1⟩ = (|0⟩ - |1⟩)/√2 = |−⟩
HADAMARD = np.array([
    [1, 1],
    [1, -1]
], dtype=complex) / np.sqrt(2)

# S Gate (Phase gate, √Z)
# S|0⟩ = |0⟩, S|1⟩ = i|1⟩
S_GATE = np.array([
    [1, 0],
    [0, 1j]
], dtype=complex)

# T Gate (π/8 gate, √S)
# T|0⟩ = |0⟩, T|1⟩ = e^(iπ/4)|1⟩
T_GATE = np.array([
    [1, 0],
    [0, np.exp(1j * np.pi / 4)]
], dtype=complex)


def rotation_x(theta: float) -> np.ndarray:
    """
    Create an X-rotation gate (rotation around X-axis of Bloch sphere).
    
    Args:
        theta: Rotation angle in radians
        
    Returns:
        2x2 rotation matrix
        
    Example:
        >>> Rx_90 = rotation_x(np.pi/2)  # 90-degree X rotation
    """
    c = np.cos(theta / 2)
    s = np.sin(theta / 2)
    return np.array([
        [c, -1j * s],
        [-1j * s, c]
    ], dtype=complex)


def rotation_y(theta: float) -> np.ndarray:
    """
    Create a Y-rotation gate (rotation around Y-axis of Bloch sphere).
    
    Args:
        theta: Rotation angle in radians
        
    Returns:
        2x2 rotation matrix
    """
    c = np.cos(theta / 2)
    s = np.sin(theta / 2)
    return np.array([
        [c, -s],
        [s, c]
    ], dtype=complex)


def rotation_z(theta: float) -> np.ndarray:
    """
    Create a Z-rotation gate (rotation around Z-axis of Bloch sphere).
    
    Args:
        theta: Rotation angle in radians
        
    Returns:
        2x2 rotation matrix
    """
    return np.array([
        [np.exp(-1j * theta / 2), 0],
        [0, np.exp(1j * theta / 2)]
    ], dtype=complex)


# =============================================================================
# Two-Qubit Gates (4x4 matrices)
# =============================================================================

# CNOT (Controlled-NOT) Gate
# Flips target qubit if control qubit is |1⟩
# CNOT|00⟩ = |00⟩, CNOT|01⟩ = |01⟩, CNOT|10⟩ = |11⟩, CNOT|11⟩ = |10⟩
CNOT = np.array([
    [1, 0, 0, 0],
    [0, 1, 0, 0],
    [0, 0, 0, 1],
    [0, 0, 1, 0]
], dtype=complex)

# CZ (Controlled-Z) Gate
# Applies Z to target if control is |1⟩
CZ = np.array([
    [1, 0, 0, 0],
    [0, 1, 0, 0],
    [0, 0, 1, 0],
    [0, 0, 0, -1]
], dtype=complex)

# SWAP Gate
# Swaps the states of two qubits
SWAP = np.array([
    [1, 0, 0, 0],
    [0, 0, 1, 0],
    [0, 1, 0, 0],
    [0, 0, 0, 1]
], dtype=complex)


# =============================================================================
# Three-Qubit Gates (8x8 matrices)
# =============================================================================

# Toffoli Gate (CCNOT - doubly-controlled NOT)
# Flips target only if both controls are |1⟩
TOFFOLI = np.array([
    [1, 0, 0, 0, 0, 0, 0, 0],
    [0, 1, 0, 0, 0, 0, 0, 0],
    [0, 0, 1, 0, 0, 0, 0, 0],
    [0, 0, 0, 1, 0, 0, 0, 0],
    [0, 0, 0, 0, 1, 0, 0, 0],
    [0, 0, 0, 0, 0, 1, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 1],
    [0, 0, 0, 0, 0, 0, 1, 0]
], dtype=complex)


# =============================================================================
# Gate Information
# =============================================================================

GATE_INFO = {
    "I": {
        "name": "Identity",
        "qubits": 1,
        "description": "Does nothing - leaves state unchanged",
        "symbol": "I",
        "matrix": IDENTITY
    },
    "X": {
        "name": "Pauli-X (NOT)",
        "qubits": 1,
        "description": "Bit flip: swaps |0⟩ and |1⟩",
        "symbol": "X",
        "matrix": PAULI_X
    },
    "Y": {
        "name": "Pauli-Y",
        "qubits": 1,
        "description": "Bit and phase flip",
        "symbol": "Y",
        "matrix": PAULI_Y
    },
    "Z": {
        "name": "Pauli-Z",
        "qubits": 1,
        "description": "Phase flip: Z|1⟩ = -|1⟩",
        "symbol": "Z",
        "matrix": PAULI_Z
    },
    "H": {
        "name": "Hadamard",
        "qubits": 1,
        "description": "Creates equal superposition from basis states",
        "symbol": "H",
        "matrix": HADAMARD
    },
    "S": {
        "name": "S (Phase)",
        "qubits": 1,
        "description": "Adds i phase to |1⟩, equivalent to √Z",
        "symbol": "S",
        "matrix": S_GATE
    },
    "T": {
        "name": "T (π/8)",
        "qubits": 1,
        "description": "Adds e^(iπ/4) phase to |1⟩, equivalent to √S",
        "symbol": "T",
        "matrix": T_GATE
    },
    "CNOT": {
        "name": "Controlled-NOT",
        "qubits": 2,
        "description": "Flips target if control is |1⟩. Creates entanglement!",
        "symbol": "●─X",
        "matrix": CNOT
    },
    "CZ": {
        "name": "Controlled-Z",
        "qubits": 2,
        "description": "Applies Z to target if control is |1⟩",
        "symbol": "●─Z",
        "matrix": CZ
    },
    "SWAP": {
        "name": "SWAP",
        "qubits": 2,
        "description": "Exchanges the states of two qubits",
        "symbol": "×─×",
        "matrix": SWAP
    },
    "Toffoli": {
        "name": "Toffoli (CCNOT)",
        "qubits": 3,
        "description": "Flips target if both controls are |1⟩. Universal for classical computing!",
        "symbol": "●─●─X",
        "matrix": TOFFOLI
    }
}


def get_gate(name: str) -> np.ndarray:
    """
    Get a gate matrix by name.
    
    Args:
        name: Gate name (e.g., 'H', 'X', 'CNOT')
        
    Returns:
        numpy.ndarray: The gate matrix
        
    Example:
        >>> H = get_gate('H')
        >>> print(H)
    """
    name = name.upper()
    if name in GATE_INFO:
        return GATE_INFO[name]["matrix"]
    raise ValueError(f"Unknown gate: {name}. Available: {list(GATE_INFO.keys())}")


def explain_gate(name: str) -> str:
    """
    Get an explanation of a specific gate.
    
    Args:
        name: Gate name
        
    Returns:
        str: Explanation text
    """
    name = name.upper()
    if name not in GATE_INFO:
        return f"Unknown gate: {name}"
    
    info = GATE_INFO[name]
    return f"""
╔═══════════════════════════════════════════════════════════╗
║  Gate: {info['name']:<50} ║
╠═══════════════════════════════════════════════════════════╣
║  Symbol: {info['symbol']:<48} ║
║  Qubits: {info['qubits']:<48} ║
║  {info['description']:<56} ║
╠═══════════════════════════════════════════════════════════╣
║  Matrix:                                                  ║
{_format_matrix(info['matrix'])}╚═══════════════════════════════════════════════════════════╝
"""


def _format_matrix(matrix: np.ndarray) -> str:
    """Format a matrix for display."""
    lines = []
    for row in matrix:
        row_str = "║  "
        for val in row:
            if abs(val.imag) < 1e-10:
                row_str += f"{val.real:6.3f}  "
            else:
                row_str += f"{val:10}  "
        row_str = row_str.ljust(59) + "║\n"
        lines.append(row_str)
    return "".join(lines)


def explain_gates() -> str:
    """Get an overview of all quantum gates."""
    return """
╔══════════════════════════════════════════════════════════════════╗
║                      QUANTUM GATES                                ║
╠══════════════════════════════════════════════════════════════════╣
║                                                                   ║
║  Quantum gates are the operations we perform on qubits.          ║
║  They are represented by unitary matrices (reversible!).         ║
║                                                                   ║
║  SINGLE-QUBIT GATES (2×2 matrices):                              ║
║  ┌──────────────────────────────────────────────────────────┐    ║
║  │ H (Hadamard)  - Creates superposition                    │    ║
║  │ X (Pauli-X)   - Bit flip (quantum NOT)                   │    ║
║  │ Y (Pauli-Y)   - Bit + phase flip                         │    ║
║  │ Z (Pauli-Z)   - Phase flip                               │    ║
║  │ S, T          - Phase rotations                          │    ║
║  └──────────────────────────────────────────────────────────┘    ║
║                                                                   ║
║  TWO-QUBIT GATES (4×4 matrices):                                 ║
║  ┌──────────────────────────────────────────────────────────┐    ║
║  │ CNOT (CX)     - Controlled-NOT, creates entanglement!    │    ║
║  │ CZ            - Controlled-Z                             │    ║
║  │ SWAP          - Exchanges two qubits                     │    ║
║  └──────────────────────────────────────────────────────────┘    ║
║                                                                   ║
║  KEY INSIGHT:                                                    ║
║  H + CNOT together can create entanglement:                      ║
║    |00⟩ → H on qubit 0 → (|00⟩ + |10⟩)/√2                        ║
║         → CNOT        → (|00⟩ + |11⟩)/√2 = Bell State!          ║
║                                                                   ║
╚══════════════════════════════════════════════════════════════════╝
"""


if __name__ == "__main__":
    print(explain_gates())
    
    print("\n--- Gate Examples ---\n")
    
    # Show Hadamard
    print("Hadamard Gate (H):")
    print(HADAMARD)
    
    print("\nPauli-X Gate (NOT):")
    print(PAULI_X)
    
    print("\nCNOT Gate:")
    print(CNOT)

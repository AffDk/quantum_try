"""
Qubit - The Fundamental Unit of Quantum Information.

This module provides an educational implementation of qubits,
explaining their properties and behavior in quantum computing.

Key Concepts:
    - Superposition: A qubit can be in a combination of |0⟩ and |1⟩
    - Measurement: Observing a qubit collapses it to |0⟩ or |1⟩
    - Bloch Sphere: A qubit's state can be visualized as a point on a sphere

Example:
    >>> from quantum_demo.concepts.qubit import Qubit
    >>> q = Qubit()  # Starts in |0⟩ state
    >>> q.apply_hadamard()  # Put in superposition
    >>> q.measure()  # Returns 0 or 1 with equal probability
"""

import numpy as np
from typing import Tuple, Optional


class Qubit:
    """
    Educational representation of a quantum bit (qubit).
    
    A qubit is the fundamental unit of quantum information. Unlike
    classical bits which are either 0 or 1, qubits can exist in a
    superposition of both states simultaneously.
    
    The state is represented as: |ψ⟩ = α|0⟩ + β|1⟩
    where α and β are complex numbers satisfying |α|² + |β|² = 1
    
    Attributes:
        alpha (complex): Amplitude for |0⟩ state
        beta (complex): Amplitude for |1⟩ state
        
    Example:
        >>> q = Qubit()
        >>> print(q)
        |ψ⟩ = (1.000+0.000j)|0⟩ + (0.000+0.000j)|1⟩
        
        >>> q.apply_hadamard()
        >>> print(q.probabilities())
        (0.5, 0.5)  # Equal probability of 0 or 1
    """
    
    def __init__(self, alpha: complex = 1.0, beta: complex = 0.0):
        """
        Initialize a qubit.
        
        Args:
            alpha: Amplitude for |0⟩ state (default: 1, meaning qubit is in |0⟩)
            beta: Amplitude for |1⟩ state (default: 0)
            
        Note:
            The amplitudes are automatically normalized to ensure
            |α|² + |β|² = 1 (valid quantum state).
        """
        self.alpha = complex(alpha)
        self.beta = complex(beta)
        self._normalize()
    
    def _normalize(self):
        """Ensure the state is normalized (probabilities sum to 1)."""
        norm = np.sqrt(abs(self.alpha)**2 + abs(self.beta)**2)
        if norm > 0:
            self.alpha /= norm
            self.beta /= norm
    
    @classmethod
    def zero(cls) -> 'Qubit':
        """
        Create a qubit in the |0⟩ state.
        
        This is the "ground state" - the qubit is definitely 0.
        
        Returns:
            Qubit: A qubit in state |0⟩
        """
        return cls(alpha=1.0, beta=0.0)
    
    @classmethod
    def one(cls) -> 'Qubit':
        """
        Create a qubit in the |1⟩ state.
        
        The qubit is definitely 1 when measured.
        
        Returns:
            Qubit: A qubit in state |1⟩
        """
        return cls(alpha=0.0, beta=1.0)
    
    @classmethod
    def plus(cls) -> 'Qubit':
        """
        Create a qubit in the |+⟩ state (equal superposition).
        
        |+⟩ = (|0⟩ + |1⟩) / √2
        
        This state has 50% probability of measuring 0 or 1.
        
        Returns:
            Qubit: A qubit in superposition
        """
        return cls(alpha=1/np.sqrt(2), beta=1/np.sqrt(2))
    
    @classmethod
    def minus(cls) -> 'Qubit':
        """
        Create a qubit in the |−⟩ state.
        
        |−⟩ = (|0⟩ − |1⟩) / √2
        
        This state also has 50% probability of 0 or 1, but with
        a phase difference from |+⟩.
        
        Returns:
            Qubit: A qubit in |−⟩ state
        """
        return cls(alpha=1/np.sqrt(2), beta=-1/np.sqrt(2))
    
    @property
    def state_vector(self) -> np.ndarray:
        """
        Get the state as a column vector.
        
        Returns:
            numpy array: [α, β]ᵀ
        """
        return np.array([self.alpha, self.beta], dtype=complex)
    
    def probabilities(self) -> Tuple[float, float]:
        """
        Get the probability of measuring 0 or 1.
        
        The probability is the square of the amplitude's magnitude.
        
        Returns:
            Tuple[float, float]: (P(0), P(1)) probabilities
            
        Example:
            >>> q = Qubit.plus()
            >>> q.probabilities()
            (0.5, 0.5)
        """
        p0 = abs(self.alpha) ** 2
        p1 = abs(self.beta) ** 2
        return (p0, p1)
    
    def measure(self) -> int:
        """
        Measure the qubit, collapsing it to |0⟩ or |1⟩.
        
        This simulates quantum measurement:
        - Returns 0 with probability |α|²
        - Returns 1 with probability |β|²
        - The qubit collapses to the measured state
        
        Returns:
            int: 0 or 1
            
        Side Effects:
            The qubit's state is collapsed to the measured result.
            
        Example:
            >>> q = Qubit.plus()
            >>> result = q.measure()  # Returns 0 or 1
            >>> q.probabilities()  # Now (1,0) or (0,1)
        """
        p0, p1 = self.probabilities()
        result = np.random.choice([0, 1], p=[p0, p1])
        
        # Collapse the state
        if result == 0:
            self.alpha = 1.0
            self.beta = 0.0
        else:
            self.alpha = 0.0
            self.beta = 1.0
        
        return result
    
    def apply_gate(self, gate_matrix: np.ndarray) -> 'Qubit':
        """
        Apply a 2x2 gate matrix to this qubit.
        
        Args:
            gate_matrix: 2x2 unitary matrix
            
        Returns:
            Qubit: Self, for method chaining
            
        Example:
            >>> H = np.array([[1, 1], [1, -1]]) / np.sqrt(2)
            >>> q = Qubit.zero()
            >>> q.apply_gate(H)  # Apply Hadamard
        """
        new_state = gate_matrix @ self.state_vector
        self.alpha = new_state[0]
        self.beta = new_state[1]
        self._normalize()
        return self
    
    def apply_hadamard(self) -> 'Qubit':
        """
        Apply the Hadamard gate (H).
        
        The Hadamard gate creates superposition:
        - H|0⟩ = |+⟩ = (|0⟩ + |1⟩) / √2
        - H|1⟩ = |−⟩ = (|0⟩ − |1⟩) / √2
        
        This is one of the most important gates in quantum computing!
        
        Returns:
            Qubit: Self, for method chaining
        """
        H = np.array([[1, 1], [1, -1]], dtype=complex) / np.sqrt(2)
        return self.apply_gate(H)
    
    def apply_pauli_x(self) -> 'Qubit':
        """
        Apply the Pauli-X gate (quantum NOT gate).
        
        Flips |0⟩ ↔ |1⟩:
        - X|0⟩ = |1⟩
        - X|1⟩ = |0⟩
        
        Returns:
            Qubit: Self, for method chaining
        """
        X = np.array([[0, 1], [1, 0]], dtype=complex)
        return self.apply_gate(X)
    
    def apply_pauli_z(self) -> 'Qubit':
        """
        Apply the Pauli-Z gate (phase flip).
        
        Adds a phase to |1⟩:
        - Z|0⟩ = |0⟩
        - Z|1⟩ = −|1⟩
        
        Returns:
            Qubit: Self, for method chaining
        """
        Z = np.array([[1, 0], [0, -1]], dtype=complex)
        return self.apply_gate(Z)
    
    def is_in_superposition(self, threshold: float = 0.01) -> bool:
        """
        Check if the qubit is in superposition.
        
        A qubit is in superposition if both amplitudes are non-negligible.
        
        Args:
            threshold: Minimum amplitude magnitude to be considered non-zero
            
        Returns:
            bool: True if in superposition
        """
        p0, p1 = self.probabilities()
        return p0 > threshold and p1 > threshold
    
    def __repr__(self) -> str:
        """String representation of the qubit state."""
        return f"|ψ⟩ = ({self.alpha:.3f})|0⟩ + ({self.beta:.3f})|1⟩"
    
    def __str__(self) -> str:
        """Human-readable state description."""
        p0, p1 = self.probabilities()
        
        if p0 > 0.99:
            return "|0⟩"
        elif p1 > 0.99:
            return "|1⟩"
        elif abs(p0 - 0.5) < 0.01:
            if abs(self.beta.imag) < 0.01 and self.beta.real > 0:
                return "|+⟩"
            elif abs(self.beta.imag) < 0.01 and self.beta.real < 0:
                return "|−⟩"
        
        return f"|ψ⟩ = ({self.alpha:.3f})|0⟩ + ({self.beta:.3f})|1⟩"


# Educational constants
QUBIT_ZERO = "|0⟩"  # Computational basis state 0
QUBIT_ONE = "|1⟩"   # Computational basis state 1
QUBIT_PLUS = "|+⟩"  # Equal superposition (|0⟩ + |1⟩)/√2
QUBIT_MINUS = "|−⟩" # Equal superposition (|0⟩ − |1⟩)/√2


def explain_qubit() -> str:
    """
    Get an educational explanation of qubits.
    
    Returns:
        str: Explanation text
    """
    return """
╔══════════════════════════════════════════════════════════════════╗
║                           QUBIT                                   ║
╠══════════════════════════════════════════════════════════════════╣
║                                                                   ║
║  A qubit (quantum bit) is the basic unit of quantum information. ║
║                                                                   ║
║  Classical Bit:  Can be 0 OR 1                                   ║
║  Quantum Bit:    Can be 0 AND 1 simultaneously! (superposition)  ║
║                                                                   ║
║  Mathematical representation:                                     ║
║    |ψ⟩ = α|0⟩ + β|1⟩                                             ║
║                                                                   ║
║  Where:                                                          ║
║    • α and β are complex numbers (amplitudes)                    ║
║    • |α|² = probability of measuring 0                           ║
║    • |β|² = probability of measuring 1                           ║
║    • |α|² + |β|² = 1 (probabilities sum to 1)                    ║
║                                                                   ║
║  Key Insight:                                                    ║
║    When we measure a qubit, the superposition "collapses"        ║
║    and we get either 0 or 1 - never both!                        ║
║                                                                   ║
╚══════════════════════════════════════════════════════════════════╝
"""


if __name__ == "__main__":
    print(explain_qubit())
    
    print("\n--- Qubit Demo ---\n")
    
    # Create a qubit in |0⟩
    q = Qubit.zero()
    print(f"Initial state: {q}")
    print(f"Probabilities: P(0)={q.probabilities()[0]:.2f}, P(1)={q.probabilities()[1]:.2f}")
    
    # Apply Hadamard to create superposition
    print("\nApplying Hadamard gate...")
    q.apply_hadamard()
    print(f"After H: {q}")
    print(f"Probabilities: P(0)={q.probabilities()[0]:.2f}, P(1)={q.probabilities()[1]:.2f}")
    print(f"In superposition: {q.is_in_superposition()}")
    
    # Measure
    print("\nMeasuring qubit...")
    result = q.measure()
    print(f"Measurement result: {result}")
    print(f"After measurement: {q}")
    print(f"In superposition: {q.is_in_superposition()}")

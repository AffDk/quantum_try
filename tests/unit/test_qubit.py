"""
Unit tests for the qubit concept module.

Tests educational qubit representation and operations.
"""

import pytest
import numpy as np
from quantum_demo.concepts.qubit import Qubit, explain_qubit


class TestQubitCreation:
    """Tests for Qubit instantiation."""
    
    def test_default_creates_zero_state(self):
        """Default qubit should be in |0⟩ state."""
        q = Qubit()
        
        assert q.alpha == 1.0
        assert q.beta == 0.0
    
    def test_zero_class_method(self):
        """Qubit.zero() should create |0⟩ state."""
        q = Qubit.zero()
        
        assert q.alpha == 1.0
        assert q.beta == 0.0
    
    def test_one_class_method(self):
        """Qubit.one() should create |1⟩ state."""
        q = Qubit.one()
        
        assert q.alpha == 0.0
        assert q.beta == 1.0
    
    def test_plus_class_method(self):
        """Qubit.plus() should create |+⟩ superposition."""
        q = Qubit.plus()
        
        expected = 1 / np.sqrt(2)
        assert abs(q.alpha - expected) < 1e-10
        assert abs(q.beta - expected) < 1e-10
    
    def test_minus_class_method(self):
        """Qubit.minus() should create |−⟩ superposition."""
        q = Qubit.minus()
        
        expected = 1 / np.sqrt(2)
        assert abs(q.alpha - expected) < 1e-10
        assert abs(q.beta + expected) < 1e-10  # Negative
    
    def test_auto_normalization(self):
        """Qubit should automatically normalize state."""
        q = Qubit(alpha=3, beta=4)  # 3² + 4² = 25, should normalize
        
        p0, p1 = q.probabilities()
        assert abs(p0 + p1 - 1.0) < 1e-10  # Probabilities sum to 1


class TestQubitProbabilities:
    """Tests for probability calculations."""
    
    def test_zero_state_probabilities(self):
        """P(0)=1, P(1)=0 for |0⟩ state."""
        q = Qubit.zero()
        p0, p1 = q.probabilities()
        
        assert p0 == 1.0
        assert p1 == 0.0
    
    def test_one_state_probabilities(self):
        """P(0)=0, P(1)=1 for |1⟩ state."""
        q = Qubit.one()
        p0, p1 = q.probabilities()
        
        assert p0 == 0.0
        assert p1 == 1.0
    
    def test_plus_state_probabilities(self):
        """P(0)=0.5, P(1)=0.5 for |+⟩ state."""
        q = Qubit.plus()
        p0, p1 = q.probabilities()
        
        assert abs(p0 - 0.5) < 1e-10
        assert abs(p1 - 0.5) < 1e-10


class TestQubitMeasurement:
    """Tests for qubit measurement."""
    
    def test_zero_state_always_measures_zero(self):
        """Measuring |0⟩ should always return 0."""
        q = Qubit.zero()
        
        for _ in range(10):
            q_copy = Qubit.zero()
            assert q_copy.measure() == 0
    
    def test_one_state_always_measures_one(self):
        """Measuring |1⟩ should always return 1."""
        for _ in range(10):
            q = Qubit.one()
            assert q.measure() == 1
    
    def test_measurement_collapses_state(self):
        """Measurement should collapse superposition."""
        q = Qubit.plus()
        
        # Before measurement, in superposition
        assert q.is_in_superposition()
        
        # Measure
        result = q.measure()
        
        # After measurement, not in superposition
        assert not q.is_in_superposition()
        
        # State should be collapsed
        if result == 0:
            assert q.alpha == 1.0
            assert q.beta == 0.0
        else:
            assert q.alpha == 0.0
            assert q.beta == 1.0
    
    def test_plus_state_produces_both_outcomes(self):
        """Measuring |+⟩ many times should produce both 0 and 1."""
        zeros = 0
        ones = 0
        
        for _ in range(100):
            q = Qubit.plus()
            result = q.measure()
            if result == 0:
                zeros += 1
            else:
                ones += 1
        
        # Both should occur (with very high probability)
        assert zeros > 0
        assert ones > 0
        # Roughly equal (allow variance)
        assert 30 < zeros < 70
        assert 30 < ones < 70


class TestQubitGates:
    """Tests for gate applications."""
    
    def test_hadamard_on_zero(self):
        """H|0⟩ = |+⟩"""
        q = Qubit.zero()
        q.apply_hadamard()
        
        p0, p1 = q.probabilities()
        assert abs(p0 - 0.5) < 1e-10
        assert abs(p1 - 0.5) < 1e-10
    
    def test_hadamard_on_one(self):
        """H|1⟩ = |−⟩"""
        q = Qubit.one()
        q.apply_hadamard()
        
        p0, p1 = q.probabilities()
        assert abs(p0 - 0.5) < 1e-10
        assert abs(p1 - 0.5) < 1e-10
        # Beta should be negative for |−⟩
        assert q.beta.real < 0
    
    def test_double_hadamard_returns_original(self):
        """HH|0⟩ = |0⟩"""
        q = Qubit.zero()
        q.apply_hadamard()
        q.apply_hadamard()
        
        assert abs(q.alpha - 1.0) < 1e-10
        assert abs(q.beta) < 1e-10
    
    def test_pauli_x_flips_zero_to_one(self):
        """X|0⟩ = |1⟩"""
        q = Qubit.zero()
        q.apply_pauli_x()
        
        assert abs(q.alpha) < 1e-10
        assert abs(q.beta - 1.0) < 1e-10
    
    def test_pauli_x_flips_one_to_zero(self):
        """X|1⟩ = |0⟩"""
        q = Qubit.one()
        q.apply_pauli_x()
        
        assert abs(q.alpha - 1.0) < 1e-10
        assert abs(q.beta) < 1e-10
    
    def test_pauli_z_on_zero(self):
        """Z|0⟩ = |0⟩"""
        q = Qubit.zero()
        q.apply_pauli_z()
        
        assert abs(q.alpha - 1.0) < 1e-10
        assert abs(q.beta) < 1e-10
    
    def test_pauli_z_on_one(self):
        """Z|1⟩ = -|1⟩"""
        q = Qubit.one()
        q.apply_pauli_z()
        
        assert abs(q.alpha) < 1e-10
        assert abs(q.beta + 1.0) < 1e-10  # Negative
    
    def test_gate_method_chaining(self):
        """Gates should support method chaining."""
        q = Qubit.zero()
        result = q.apply_hadamard().apply_pauli_x().apply_hadamard()
        
        assert result is q  # Same object returned


class TestQubitSuperposition:
    """Tests for superposition detection."""
    
    def test_zero_is_not_superposition(self):
        """Basis state |0⟩ is not in superposition."""
        q = Qubit.zero()
        assert not q.is_in_superposition()
    
    def test_one_is_not_superposition(self):
        """Basis state |1⟩ is not in superposition."""
        q = Qubit.one()
        assert not q.is_in_superposition()
    
    def test_plus_is_superposition(self):
        """State |+⟩ is in superposition."""
        q = Qubit.plus()
        assert q.is_in_superposition()
    
    def test_minus_is_superposition(self):
        """State |−⟩ is in superposition."""
        q = Qubit.minus()
        assert q.is_in_superposition()


class TestQubitStateVector:
    """Tests for state vector representation."""
    
    def test_state_vector_shape(self):
        """State vector should be length-2 array."""
        q = Qubit()
        sv = q.state_vector
        
        assert sv.shape == (2,)
    
    def test_state_vector_values(self):
        """State vector should contain amplitudes."""
        q = Qubit(alpha=0.6, beta=0.8)
        q._normalize()  # Ensure normalized
        sv = q.state_vector
        
        assert sv[0] == q.alpha
        assert sv[1] == q.beta


class TestQubitRepresentation:
    """Tests for string representation."""
    
    def test_repr_format(self):
        """__repr__ should show state vector notation."""
        q = Qubit.zero()
        rep = repr(q)
        
        assert '|ψ⟩' in rep
        assert '|0⟩' in rep
        assert '|1⟩' in rep
    
    def test_str_for_basis_states(self):
        """__str__ should show simple notation for basis states."""
        q0 = Qubit.zero()
        q1 = Qubit.one()
        
        assert str(q0) == '|0⟩'
        assert str(q1) == '|1⟩'


class TestExplainQubit:
    """Tests for educational explanation."""
    
    def test_explain_returns_string(self):
        """explain_qubit should return a string."""
        explanation = explain_qubit()
        assert isinstance(explanation, str)
    
    def test_explain_covers_key_concepts(self):
        """Explanation should cover key concepts."""
        explanation = explain_qubit()
        
        assert 'superposition' in explanation.lower()
        assert 'measure' in explanation.lower()
        assert '|0⟩' in explanation
        assert '|1⟩' in explanation

"""
Unit tests for the gates concept module.

Tests quantum gate matrices and utilities.
"""

import pytest
import numpy as np
from quantum_demo.concepts.gates import (
    IDENTITY, PAULI_X, PAULI_Y, PAULI_Z, HADAMARD,
    S_GATE, T_GATE, CNOT, CZ, SWAP, TOFFOLI,
    rotation_x, rotation_y, rotation_z,
    get_gate, explain_gate, explain_gates, GATE_INFO
)


class TestGateMatrices:
    """Tests for predefined gate matrices."""
    
    def test_identity_is_identity(self):
        """Identity gate should be 2x2 identity matrix."""
        expected = np.eye(2, dtype=complex)
        np.testing.assert_array_almost_equal(IDENTITY, expected)
    
    def test_pauli_x_structure(self):
        """Pauli-X should be [[0,1],[1,0]]."""
        expected = np.array([[0, 1], [1, 0]], dtype=complex)
        np.testing.assert_array_almost_equal(PAULI_X, expected)
    
    def test_pauli_z_structure(self):
        """Pauli-Z should be [[1,0],[0,-1]]."""
        expected = np.array([[1, 0], [0, -1]], dtype=complex)
        np.testing.assert_array_almost_equal(PAULI_Z, expected)
    
    def test_hadamard_normalization(self):
        """Hadamard should have 1/√2 factor."""
        factor = 1 / np.sqrt(2)
        expected = np.array([[1, 1], [1, -1]], dtype=complex) * factor
        np.testing.assert_array_almost_equal(HADAMARD, expected)


class TestGateUnitarity:
    """Tests that gates are unitary (reversible)."""
    
    def is_unitary(self, matrix):
        """Check if matrix is unitary: U†U = I"""
        product = np.conj(matrix.T) @ matrix
        return np.allclose(product, np.eye(len(matrix)))
    
    def test_identity_is_unitary(self):
        """Identity gate should be unitary."""
        assert self.is_unitary(IDENTITY)
    
    def test_pauli_x_is_unitary(self):
        """Pauli-X gate should be unitary."""
        assert self.is_unitary(PAULI_X)
    
    def test_pauli_y_is_unitary(self):
        """Pauli-Y gate should be unitary."""
        assert self.is_unitary(PAULI_Y)
    
    def test_pauli_z_is_unitary(self):
        """Pauli-Z gate should be unitary."""
        assert self.is_unitary(PAULI_Z)
    
    def test_hadamard_is_unitary(self):
        """Hadamard gate should be unitary."""
        assert self.is_unitary(HADAMARD)
    
    def test_s_gate_is_unitary(self):
        """S gate should be unitary."""
        assert self.is_unitary(S_GATE)
    
    def test_t_gate_is_unitary(self):
        """T gate should be unitary."""
        assert self.is_unitary(T_GATE)
    
    def test_cnot_is_unitary(self):
        """CNOT gate should be unitary."""
        assert self.is_unitary(CNOT)
    
    def test_cz_is_unitary(self):
        """CZ gate should be unitary."""
        assert self.is_unitary(CZ)
    
    def test_swap_is_unitary(self):
        """SWAP gate should be unitary."""
        assert self.is_unitary(SWAP)
    
    def test_toffoli_is_unitary(self):
        """Toffoli gate should be unitary."""
        assert self.is_unitary(TOFFOLI)


class TestGateHermiticity:
    """Tests for Hermitian gates (self-inverse)."""
    
    def test_pauli_x_is_hermitian(self):
        """Pauli-X should be Hermitian (X† = X)."""
        np.testing.assert_array_almost_equal(np.conj(PAULI_X.T), PAULI_X)
    
    def test_pauli_y_is_hermitian(self):
        """Pauli-Y should be Hermitian."""
        np.testing.assert_array_almost_equal(np.conj(PAULI_Y.T), PAULI_Y)
    
    def test_pauli_z_is_hermitian(self):
        """Pauli-Z should be Hermitian."""
        np.testing.assert_array_almost_equal(np.conj(PAULI_Z.T), PAULI_Z)
    
    def test_hadamard_is_hermitian(self):
        """Hadamard should be Hermitian (H† = H)."""
        np.testing.assert_array_almost_equal(np.conj(HADAMARD.T), HADAMARD)


class TestGateSelfInverse:
    """Tests for self-inverse gates (applying twice = identity)."""
    
    def test_pauli_x_is_self_inverse(self):
        """X² = I"""
        result = PAULI_X @ PAULI_X
        np.testing.assert_array_almost_equal(result, IDENTITY)
    
    def test_pauli_z_is_self_inverse(self):
        """Z² = I"""
        result = PAULI_Z @ PAULI_Z
        np.testing.assert_array_almost_equal(result, IDENTITY)
    
    def test_hadamard_is_self_inverse(self):
        """H² = I"""
        result = HADAMARD @ HADAMARD
        np.testing.assert_array_almost_equal(result, IDENTITY)
    
    def test_cnot_is_self_inverse(self):
        """CNOT² = I"""
        result = CNOT @ CNOT
        np.testing.assert_array_almost_equal(result, np.eye(4))
    
    def test_swap_is_self_inverse(self):
        """SWAP² = I"""
        result = SWAP @ SWAP
        np.testing.assert_array_almost_equal(result, np.eye(4))


class TestRotationGates:
    """Tests for parameterized rotation gates."""
    
    def test_rotation_x_zero_is_identity(self):
        """Rx(0) = I"""
        rx0 = rotation_x(0)
        np.testing.assert_array_almost_equal(rx0, IDENTITY)
    
    def test_rotation_y_zero_is_identity(self):
        """Ry(0) = I"""
        ry0 = rotation_y(0)
        np.testing.assert_array_almost_equal(ry0, IDENTITY)
    
    def test_rotation_z_zero_is_identity(self):
        """Rz(0) = I"""
        rz0 = rotation_z(0)
        np.testing.assert_array_almost_equal(rz0, IDENTITY)
    
    def test_rotation_x_pi_is_pauli_x(self):
        """Rx(π) ≈ -iX (up to global phase)"""
        rx_pi = rotation_x(np.pi)
        # Rx(π) = -iX, so Rx(π)² = -X² = -I
        result = rx_pi @ rx_pi
        np.testing.assert_array_almost_equal(result, -IDENTITY)
    
    def test_rotation_gates_are_unitary(self):
        """All rotation gates should be unitary."""
        for angle in [0, np.pi/4, np.pi/2, np.pi, 3*np.pi/2]:
            rx = rotation_x(angle)
            ry = rotation_y(angle)
            rz = rotation_z(angle)
            
            for gate in [rx, ry, rz]:
                product = np.conj(gate.T) @ gate
                np.testing.assert_array_almost_equal(product, IDENTITY)


class TestGateShapes:
    """Tests for gate matrix dimensions."""
    
    def test_single_qubit_gate_shapes(self):
        """Single-qubit gates should be 2x2."""
        for gate in [IDENTITY, PAULI_X, PAULI_Y, PAULI_Z, HADAMARD, S_GATE, T_GATE]:
            assert gate.shape == (2, 2)
    
    def test_two_qubit_gate_shapes(self):
        """Two-qubit gates should be 4x4."""
        for gate in [CNOT, CZ, SWAP]:
            assert gate.shape == (4, 4)
    
    def test_three_qubit_gate_shapes(self):
        """Three-qubit gates should be 8x8."""
        assert TOFFOLI.shape == (8, 8)


class TestCNOTBehavior:
    """Tests for CNOT gate behavior on basis states."""
    
    def test_cnot_on_00(self):
        """CNOT|00⟩ = |00⟩"""
        state_00 = np.array([1, 0, 0, 0], dtype=complex)
        result = CNOT @ state_00
        np.testing.assert_array_almost_equal(result, state_00)
    
    def test_cnot_on_01(self):
        """CNOT|01⟩ = |01⟩"""
        state_01 = np.array([0, 1, 0, 0], dtype=complex)
        result = CNOT @ state_01
        np.testing.assert_array_almost_equal(result, state_01)
    
    def test_cnot_on_10(self):
        """CNOT|10⟩ = |11⟩ (flips target when control is 1)"""
        state_10 = np.array([0, 0, 1, 0], dtype=complex)
        state_11 = np.array([0, 0, 0, 1], dtype=complex)
        result = CNOT @ state_10
        np.testing.assert_array_almost_equal(result, state_11)
    
    def test_cnot_on_11(self):
        """CNOT|11⟩ = |10⟩"""
        state_11 = np.array([0, 0, 0, 1], dtype=complex)
        state_10 = np.array([0, 0, 1, 0], dtype=complex)
        result = CNOT @ state_11
        np.testing.assert_array_almost_equal(result, state_10)


class TestGetGate:
    """Tests for get_gate utility function."""
    
    def test_get_known_gates(self):
        """Should return correct matrices for known gates."""
        np.testing.assert_array_equal(get_gate('H'), HADAMARD)
        np.testing.assert_array_equal(get_gate('X'), PAULI_X)
        np.testing.assert_array_equal(get_gate('CNOT'), CNOT)
    
    def test_case_insensitive(self):
        """Gate names should be case insensitive."""
        np.testing.assert_array_equal(get_gate('h'), HADAMARD)
        np.testing.assert_array_equal(get_gate('H'), HADAMARD)
        np.testing.assert_array_equal(get_gate('cnot'), CNOT)
    
    def test_unknown_gate_raises_error(self):
        """Should raise ValueError for unknown gates."""
        with pytest.raises(ValueError):
            get_gate('UNKNOWN')


class TestGateInfo:
    """Tests for gate information dictionary."""
    
    def test_all_gates_have_info(self):
        """All predefined gates should have info entries."""
        required_gates = ['I', 'X', 'Y', 'Z', 'H', 'S', 'T', 'CNOT', 'CZ', 'SWAP']
        for gate in required_gates:
            assert gate in GATE_INFO
    
    def test_gate_info_structure(self):
        """Gate info should have required fields."""
        required_fields = ['name', 'qubits', 'description', 'symbol', 'matrix']
        for gate_name, info in GATE_INFO.items():
            for field in required_fields:
                assert field in info, f"Gate {gate_name} missing field {field}"


class TestExplainFunctions:
    """Tests for explanation functions."""
    
    def test_explain_gate_returns_string(self):
        """explain_gate should return a string."""
        result = explain_gate('H')
        assert isinstance(result, str)
    
    def test_explain_gate_includes_name(self):
        """Explanation should include gate name."""
        result = explain_gate('H')
        assert 'Hadamard' in result
    
    def test_explain_gates_overview(self):
        """explain_gates should return overview text."""
        result = explain_gates()
        assert isinstance(result, str)
        assert 'QUANTUM GATES' in result
    
    def test_explain_unknown_gate(self):
        """Should handle unknown gate gracefully."""
        result = explain_gate('UNKNOWN')
        assert 'Unknown' in result

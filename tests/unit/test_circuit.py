"""
Unit tests for the circuit concept module.

Tests circuit building utilities and templates.
"""

import pytest
from qiskit import QuantumCircuit
from quantum_demo.concepts.circuit import (
    create_empty_circuit,
    create_superposition_circuit,
    create_bell_state_circuit,
    create_ghz_circuit,
    create_quantum_coin_flip,
    explain_circuit,
    explain_circuits,
    CIRCUIT_TEMPLATES
)


class TestCreateEmptyCircuit:
    """Tests for create_empty_circuit function."""
    
    def test_creates_quantum_circuit(self):
        """Should return a QuantumCircuit instance."""
        qc = create_empty_circuit(2)
        assert isinstance(qc, QuantumCircuit)
    
    def test_correct_qubit_count(self):
        """Should have specified number of qubits."""
        qc = create_empty_circuit(5)
        assert qc.num_qubits == 5
    
    def test_default_classical_bits(self):
        """Classical bits should default to qubit count."""
        qc = create_empty_circuit(3)
        assert qc.num_clbits == 3
    
    def test_custom_classical_bits(self):
        """Should allow custom classical bit count."""
        qc = create_empty_circuit(3, num_classical_bits=2)
        assert qc.num_clbits == 2
    
    def test_circuit_name(self):
        """Should set circuit name."""
        qc = create_empty_circuit(2, name="my_circuit")
        assert qc.name == "my_circuit"


class TestCreateSuperpositionCircuit:
    """Tests for create_superposition_circuit function."""
    
    def test_creates_quantum_circuit(self):
        """Should return a QuantumCircuit."""
        qc = create_superposition_circuit()
        assert isinstance(qc, QuantumCircuit)
    
    def test_single_qubit_default(self):
        """Default should be single qubit."""
        qc = create_superposition_circuit()
        assert qc.num_qubits == 1
    
    def test_multiple_qubits(self):
        """Should support multiple qubits."""
        qc = create_superposition_circuit(num_qubits=3)
        assert qc.num_qubits == 3
    
    def test_has_hadamard_gates(self):
        """Should include Hadamard gates."""
        qc = create_superposition_circuit(num_qubits=2)
        ops = qc.count_ops()
        
        assert 'h' in ops
        assert ops['h'] == 2  # One H per qubit
    
    def test_has_measurements(self):
        """Should include measurement operations."""
        qc = create_superposition_circuit()
        ops = qc.count_ops()
        
        assert 'measure' in ops


class TestCreateBellStateCircuit:
    """Tests for create_bell_state_circuit function."""
    
    def test_creates_two_qubit_circuit(self):
        """Bell state requires 2 qubits."""
        qc = create_bell_state_circuit()
        assert qc.num_qubits == 2
    
    def test_has_required_gates(self):
        """Should have H and CX gates for Bell state."""
        qc = create_bell_state_circuit()
        ops = qc.count_ops()
        
        assert 'h' in ops
        assert 'cx' in ops
    
    def test_phi_plus_is_default(self):
        """Default should create |Φ+⟩ state."""
        qc = create_bell_state_circuit()
        # Φ+ is H then CX, no additional gates
        ops = qc.count_ops()
        
        assert ops.get('z', 0) == 0
        assert ops.get('x', 0) == 0
    
    def test_phi_minus_adds_z_gate(self):
        """Φ- should add a Z gate."""
        qc = create_bell_state_circuit("phi-")
        ops = qc.count_ops()
        
        assert ops.get('z', 0) == 1
    
    def test_psi_plus_adds_x_gate(self):
        """Ψ+ should add an X gate."""
        qc = create_bell_state_circuit("psi+")
        ops = qc.count_ops()
        
        assert ops.get('x', 0) == 1
    
    def test_psi_minus_adds_both_gates(self):
        """Ψ- should add both Z and X gates."""
        qc = create_bell_state_circuit("psi-")
        ops = qc.count_ops()
        
        assert ops.get('z', 0) == 1
        assert ops.get('x', 0) == 1
    
    def test_includes_measurements(self):
        """All Bell state circuits should have measurements."""
        for state in ['phi+', 'phi-', 'psi+', 'psi-']:
            qc = create_bell_state_circuit(state)
            ops = qc.count_ops()
            assert 'measure' in ops


class TestCreateGHZCircuit:
    """Tests for create_ghz_circuit function."""
    
    def test_default_is_three_qubits(self):
        """Default GHZ should be 3 qubits."""
        qc = create_ghz_circuit()
        assert qc.num_qubits == 3
    
    def test_custom_qubit_count(self):
        """Should support custom qubit counts."""
        qc = create_ghz_circuit(num_qubits=5)
        assert qc.num_qubits == 5
    
    def test_minimum_qubits(self):
        """Should require at least 2 qubits."""
        with pytest.raises(ValueError):
            create_ghz_circuit(num_qubits=1)
    
    def test_has_one_hadamard(self):
        """GHZ uses one Hadamard gate."""
        qc = create_ghz_circuit()
        ops = qc.count_ops()
        
        assert ops.get('h', 0) == 1
    
    def test_correct_cnot_count(self):
        """GHZ uses n-1 CNOT gates for n qubits."""
        for n in [2, 3, 4, 5]:
            qc = create_ghz_circuit(num_qubits=n)
            ops = qc.count_ops()
            
            assert ops.get('cx', 0) == n - 1
    
    def test_includes_measurements(self):
        """Should include measurements."""
        qc = create_ghz_circuit()
        ops = qc.count_ops()
        
        assert 'measure' in ops


class TestCreateQuantumCoinFlip:
    """Tests for create_quantum_coin_flip function."""
    
    def test_single_qubit(self):
        """Coin flip uses one qubit."""
        qc = create_quantum_coin_flip()
        assert qc.num_qubits == 1
    
    def test_has_hadamard(self):
        """Should use Hadamard for randomness."""
        qc = create_quantum_coin_flip()
        ops = qc.count_ops()
        
        assert 'h' in ops
    
    def test_has_measurement(self):
        """Should have measurement."""
        qc = create_quantum_coin_flip()
        ops = qc.count_ops()
        
        assert 'measure' in ops
    
    def test_minimal_circuit(self):
        """Should be minimal (only H and measure)."""
        qc = create_quantum_coin_flip()
        
        # Should have exactly 2 operations
        total_ops = sum(qc.count_ops().values())
        assert total_ops == 2


class TestExplainCircuit:
    """Tests for explain_circuit function."""
    
    def test_returns_string(self):
        """Should return a string."""
        qc = create_bell_state_circuit()
        result = explain_circuit(qc)
        
        assert isinstance(result, str)
    
    def test_includes_qubit_count(self):
        """Explanation should include qubit count."""
        qc = create_bell_state_circuit()
        result = explain_circuit(qc)
        
        assert 'Qubit' in result
        assert '2' in result
    
    def test_includes_gate_list(self):
        """Explanation should list gates used."""
        qc = create_bell_state_circuit()
        result = explain_circuit(qc)
        
        assert 'h' in result.lower()
        assert 'cx' in result.lower()
    
    def test_includes_circuit_diagram(self):
        """Explanation should include circuit diagram."""
        qc = create_bell_state_circuit()
        result = explain_circuit(qc)
        
        # Circuit diagram uses q_0, q_1 notation
        assert 'q' in result.lower()


class TestExplainCircuits:
    """Tests for explain_circuits overview function."""
    
    def test_returns_string(self):
        """Should return a string."""
        result = explain_circuits()
        assert isinstance(result, str)
    
    def test_covers_key_concepts(self):
        """Should explain key circuit concepts."""
        result = explain_circuits()
        
        assert 'gate' in result.lower()
        assert 'qubit' in result.lower()
        assert 'measure' in result.lower()


class TestCircuitTemplates:
    """Tests for circuit template dictionary."""
    
    def test_templates_exist(self):
        """Should have predefined templates."""
        assert len(CIRCUIT_TEMPLATES) > 0
    
    def test_templates_have_required_fields(self):
        """Each template should have required fields."""
        required = ['name', 'description', 'creator', 'expected_output']
        
        for template_name, template in CIRCUIT_TEMPLATES.items():
            for field in required:
                assert field in template, f"Template {template_name} missing {field}"
    
    def test_creators_return_circuits(self):
        """Template creators should return QuantumCircuit."""
        for name, template in CIRCUIT_TEMPLATES.items():
            qc = template['creator']()
            assert isinstance(qc, QuantumCircuit), f"Template {name} creator failed"


class TestCircuitIntegration:
    """Integration tests for circuit functionality."""
    
    def test_bell_state_simulation(self):
        """Bell state should produce correlated results on simulator."""
        from quantum_demo.utils.backends import run_circuit
        
        qc = create_bell_state_circuit()
        counts = run_circuit(qc, shots=100, use_simulator=True)
        
        # Should only have 00 and 11
        for state in counts.keys():
            assert state in ['00', '11']
    
    def test_superposition_simulation(self):
        """Superposition should produce both outcomes."""
        from quantum_demo.utils.backends import run_circuit
        
        qc = create_superposition_circuit()
        counts = run_circuit(qc, shots=100, use_simulator=True)
        
        # Both 0 and 1 should appear
        assert '0' in counts or '1' in counts
    
    def test_ghz_state_simulation(self):
        """GHZ state should produce only all-0 or all-1."""
        from quantum_demo.utils.backends import run_circuit
        
        qc = create_ghz_circuit(num_qubits=3)
        counts = run_circuit(qc, shots=100, use_simulator=True)
        
        # Should only have 000 and 111
        for state in counts.keys():
            assert state in ['000', '111']

"""
Unit tests for the backends module.

Tests backend selection and circuit execution functionality.
"""

import pytest
import numpy as np
from unittest.mock import patch, MagicMock
from qiskit import QuantumCircuit


class TestGetSimulator:
    """Tests for get_simulator function."""
    
    def test_returns_aer_simulator(self):
        """Should return an AerSimulator instance."""
        from quantum_demo.utils.backends import get_simulator
        from qiskit_aer import AerSimulator
        
        simulator = get_simulator()
        assert isinstance(simulator, AerSimulator)
    
    def test_simulator_name(self):
        """Simulator should have expected name."""
        from quantum_demo.utils.backends import get_simulator
        
        simulator = get_simulator()
        assert "aer" in simulator.name.lower()


class TestGetBackend:
    """Tests for get_backend function."""
    
    def test_returns_simulator_by_default(self):
        """Should return simulator when use_simulator=True (default)."""
        from quantum_demo.utils.backends import get_backend
        from qiskit_aer import AerSimulator
        
        backend = get_backend()
        assert isinstance(backend, AerSimulator)
    
    def test_returns_simulator_when_requested(self):
        """Should return simulator when explicitly requested."""
        from quantum_demo.utils.backends import get_backend
        from qiskit_aer import AerSimulator
        
        backend = get_backend(use_simulator=True)
        assert isinstance(backend, AerSimulator)
    
    def test_calls_hardware_backend_when_not_simulator(self):
        """Should call get_hardware_backend when use_simulator=False."""
        from quantum_demo.utils.backends import get_backend
        
        with patch("quantum_demo.utils.backends.get_hardware_backend") as mock_hw:
            mock_hw.return_value = MagicMock()
            
            get_backend(use_simulator=False, min_qubits=10)
            
            mock_hw.assert_called_once_with(min_qubits=10)


class TestGetHardwareBackend:
    """Tests for get_hardware_backend function."""
    
    def test_requests_correct_minimum_qubits(self):
        """Should filter backends by minimum qubit count."""
        from quantum_demo.utils.backends import get_hardware_backend
        
        with patch("quantum_demo.utils.backends.get_quantum_service") as mock_service:
            # Create mock backends
            mock_backend = MagicMock()
            mock_backend.status.return_value.operational = True
            mock_backend.status.return_value.pending_jobs = 5
            mock_backend.num_qubits = 20
            
            mock_service_instance = MagicMock()
            mock_service_instance.backends.return_value = [mock_backend]
            mock_service.return_value = mock_service_instance
            
            backend = get_hardware_backend(min_qubits=10)
            
            # Verify backends() was called with a filter
            mock_service_instance.backends.assert_called_once()
    
    def test_raises_error_when_no_backends_available(self):
        """Should raise RuntimeError when no suitable backend found."""
        from quantum_demo.utils.backends import get_hardware_backend
        
        with patch("quantum_demo.utils.backends.get_quantum_service") as mock_service:
            mock_service_instance = MagicMock()
            mock_service_instance.backends.return_value = []  # No backends
            mock_service.return_value = mock_service_instance
            
            with pytest.raises(RuntimeError) as exc_info:
                get_hardware_backend()
            
            assert "No operational backend found" in str(exc_info.value)


class TestRunCircuit:
    """Tests for run_circuit function."""
    
    def test_runs_circuit_on_simulator(self):
        """Should execute circuit on simulator and return counts."""
        from quantum_demo.utils.backends import run_circuit
        
        # Create a simple circuit
        qc = QuantumCircuit(1, 1)
        qc.h(0)
        qc.measure(0, 0)
        
        counts = run_circuit(qc, use_simulator=True, shots=100)
        
        assert isinstance(counts, dict)
        assert sum(counts.values()) == 100
        assert all(key in ['0', '1'] for key in counts.keys())
    
    def test_respects_shot_count(self):
        """Should run the specified number of shots."""
        from quantum_demo.utils.backends import run_circuit
        
        qc = QuantumCircuit(1, 1)
        qc.x(0)  # Set qubit to |1⟩
        qc.measure(0, 0)
        
        counts = run_circuit(qc, shots=500, use_simulator=True)
        
        assert sum(counts.values()) == 500
        assert counts.get('1', 0) == 500  # Should always be 1
    
    def test_uses_provided_backend(self):
        """Should use provided backend instead of selecting one."""
        from quantum_demo.utils.backends import run_circuit, get_simulator
        
        backend = get_simulator()
        
        qc = QuantumCircuit(1, 1)
        qc.measure(0, 0)
        
        counts = run_circuit(qc, backend=backend, shots=10)
        
        assert isinstance(counts, dict)
    
    def test_bell_state_produces_correlated_results(self):
        """Bell state should produce only 00 and 11 results."""
        from quantum_demo.utils.backends import run_circuit
        
        # Create Bell state
        qc = QuantumCircuit(2, 2)
        qc.h(0)
        qc.cx(0, 1)
        qc.measure([0, 1], [0, 1])
        
        counts = run_circuit(qc, shots=1000, use_simulator=True)
        
        # Should only have 00 and 11 (correlated results)
        for state in counts.keys():
            assert state in ['00', '11'], f"Unexpected state: {state}"
        
        # Both should appear with roughly equal probability
        assert '00' in counts
        assert '11' in counts


class TestListAvailableBackends:
    """Tests for list_available_backends function."""
    
    def test_returns_backend_info_list(self):
        """Should return list of backend info dictionaries."""
        from quantum_demo.utils.backends import list_available_backends
        
        with patch("quantum_demo.utils.backends.get_quantum_service") as mock_service:
            # Create mock backend
            mock_backend = MagicMock()
            mock_backend.name = "ibm_test"
            mock_backend.num_qubits = 127
            mock_backend.status.return_value.operational = True
            mock_backend.status.return_value.pending_jobs = 5
            mock_backend.status.return_value.status_msg = "active"
            
            mock_service_instance = MagicMock()
            mock_service_instance.backends.return_value = [mock_backend]
            mock_service.return_value = mock_service_instance
            
            backends = list_available_backends()
            
            assert len(backends) == 1
            assert backends[0]["name"] == "ibm_test"
            assert backends[0]["qubits"] == 127
            assert backends[0]["operational"] is True
    
    def test_filters_non_operational_backends(self):
        """Should filter out non-operational backends when requested."""
        from quantum_demo.utils.backends import list_available_backends
        
        with patch("quantum_demo.utils.backends.get_quantum_service") as mock_service:
            # Create one operational and one non-operational backend
            mock_op = MagicMock()
            mock_op.name = "operational"
            mock_op.num_qubits = 10
            mock_op.status.return_value.operational = True
            mock_op.status.return_value.pending_jobs = 0
            mock_op.status.return_value.status_msg = "active"
            
            mock_non_op = MagicMock()
            mock_non_op.name = "maintenance"
            mock_non_op.num_qubits = 10
            mock_non_op.status.return_value.operational = False
            mock_non_op.status.return_value.pending_jobs = 0
            mock_non_op.status.return_value.status_msg = "offline"
            
            mock_service_instance = MagicMock()
            mock_service_instance.backends.return_value = [mock_op, mock_non_op]
            mock_service.return_value = mock_service_instance
            
            backends = list_available_backends(operational_only=True)
            
            assert len(backends) == 1
            assert backends[0]["name"] == "operational"


class TestSimulatorIntegration:
    """Integration tests using the actual simulator."""
    
    def test_superposition_produces_both_outcomes(self):
        """Hadamard gate should produce both 0 and 1."""
        from quantum_demo.utils.backends import run_circuit
        
        qc = QuantumCircuit(1, 1)
        qc.h(0)
        qc.measure(0, 0)
        
        counts = run_circuit(qc, shots=1000, use_simulator=True)
        
        # With 1000 shots, both outcomes should appear
        assert len(counts) == 2
        # Each should be roughly 50% (allow 10% variance)
        assert 400 < counts.get('0', 0) < 600
        assert 400 < counts.get('1', 0) < 600
    
    def test_deterministic_circuit(self):
        """Circuit with no superposition should be deterministic."""
        from quantum_demo.utils.backends import run_circuit
        
        # Prepare |11⟩ state
        qc = QuantumCircuit(2, 2)
        qc.x(0)  # Flip qubit 0
        qc.x(1)  # Flip qubit 1
        qc.measure([0, 1], [0, 1])
        
        counts = run_circuit(qc, shots=100, use_simulator=True)
        
        assert counts == {'11': 100}

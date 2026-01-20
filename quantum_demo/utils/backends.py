"""
Backend Selection and Circuit Execution.

This module provides utilities for selecting quantum backends (simulator or
real hardware) and executing quantum circuits with proper job management.

Backends:
    - Simulator: Local AerSimulator for fast testing (no API key needed)
    - Hardware: IBM Quantum backends via QiskitRuntimeService

Example:
    >>> from quantum_demo.utils.backends import get_backend, run_circuit
    >>> backend = get_backend(use_simulator=True)
    >>> result = run_circuit(circuit, backend)
"""

from typing import Optional, Union
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator


def get_simulator() -> AerSimulator:
    """
    Get the local Aer quantum simulator.
    
    The simulator runs locally without needing IBM Quantum credentials.
    Perfect for development, testing, and learning.
    
    Returns:
        AerSimulator: Local quantum simulator instance
        
    Example:
        >>> simulator = get_simulator()
        >>> print(f"Simulator: {simulator.name}")
        Simulator: aer_simulator
    """
    return AerSimulator()


def get_hardware_backend(min_qubits: int = 5):
    """
    Get the least busy IBM Quantum hardware backend.
    
    Connects to IBM Quantum and selects an operational backend
    with at least the specified number of qubits.
    
    Args:
        min_qubits: Minimum number of qubits required (default: 5)
        
    Returns:
        IBMBackend: Real quantum hardware backend
        
    Raises:
        ValueError: If credentials not configured
        RuntimeError: If no suitable backend available
        
    Example:
        >>> backend = get_hardware_backend(min_qubits=5)
        >>> print(f"Using: {backend.name}")
        Using: ibm_sherbrooke
    """
    from qiskit_ibm_runtime import QiskitRuntimeService
    from quantum_demo.utils.credentials import get_quantum_service
    
    service = get_quantum_service()
    
    # Get operational backends with enough qubits
    backends = service.backends(
        filters=lambda b: (
            b.status().operational and
            not b.status().pending_jobs > 100 and  # Avoid very busy backends
            b.num_qubits >= min_qubits
        )
    )
    
    if not backends:
        raise RuntimeError(
            f"No operational backend found with at least {min_qubits} qubits. "
            "Please try again later or reduce min_qubits."
        )
    
    # Return the least busy backend
    return min(backends, key=lambda b: b.status().pending_jobs)


def get_backend(use_simulator: bool = True, min_qubits: int = 5):
    """
    Get a quantum backend (simulator or hardware).
    
    This is the main entry point for getting a backend. It abstracts
    the choice between simulator and real hardware.
    
    Args:
        use_simulator: If True, use local simulator (default: True)
        min_qubits: For hardware, minimum qubits required (default: 5)
        
    Returns:
        Backend: Either AerSimulator or IBM Quantum hardware backend
        
    Example:
        >>> # For development/testing (fast, no credentials needed)
        >>> backend = get_backend(use_simulator=True)
        
        >>> # For real hardware (requires credentials)
        >>> backend = get_backend(use_simulator=False)
    """
    if use_simulator:
        return get_simulator()
    else:
        return get_hardware_backend(min_qubits=min_qubits)


def run_circuit(
    circuit: QuantumCircuit,
    backend=None,
    shots: int = 1024,
    use_simulator: bool = True
) -> dict:
    """
    Execute a quantum circuit and return measurement results.
    
    This function handles the differences between simulator and hardware
    execution, providing a unified interface.
    
    Args:
        circuit: The quantum circuit to execute
        backend: Backend to use (if None, one is selected automatically)
        shots: Number of times to run the circuit (default: 1024)
        use_simulator: If backend is None, use simulator (default: True)
        
    Returns:
        dict: Measurement counts, e.g., {'00': 512, '11': 512}
        
    Example:
        >>> from qiskit import QuantumCircuit
        >>> qc = QuantumCircuit(2, 2)
        >>> qc.h(0)
        >>> qc.cx(0, 1)
        >>> qc.measure([0, 1], [0, 1])
        >>> counts = run_circuit(qc, shots=1000)
        >>> print(counts)  # {'00': ~500, '11': ~500}
    """
    if backend is None:
        backend = get_backend(use_simulator=use_simulator)
    
    # Check if this is the AerSimulator
    is_simulator = hasattr(backend, 'run') and 'aer' in str(type(backend)).lower()
    
    if is_simulator:
        # Direct execution on Aer
        job = backend.run(circuit, shots=shots)
        result = job.result()
        return result.get_counts()
    else:
        # Hardware execution via Sampler
        from qiskit_ibm_runtime import SamplerV2 as Sampler
        
        sampler = Sampler(backend)
        job = sampler.run([circuit], shots=shots)
        result = job.result()
        
        # Extract counts from SamplerResult
        pub_result = result[0]
        return _extract_counts_from_result(pub_result, circuit.num_clbits)


def _extract_counts_from_result(pub_result, num_clbits: int) -> dict:
    """
    Extract measurement counts from a SamplerV2 result.
    
    Internal helper function to convert runtime results to counts dict.
    """
    counts = {}
    
    # Get the data container
    data = pub_result.data
    
    # Find the classical register (usually 'meas' or 'c')
    for attr in dir(data):
        if not attr.startswith('_'):
            bit_array = getattr(data, attr, None)
            if bit_array is not None and hasattr(bit_array, 'get_counts'):
                return bit_array.get_counts()
    
    return counts


def list_available_backends(operational_only: bool = True) -> list:
    """
    List all available IBM Quantum backends.
    
    Args:
        operational_only: If True, only show operational backends
        
    Returns:
        list: List of backend info dictionaries
        
    Example:
        >>> backends = list_available_backends()
        >>> for b in backends[:3]:
        ...     print(f"{b['name']}: {b['qubits']} qubits")
    """
    from quantum_demo.utils.credentials import get_quantum_service
    
    service = get_quantum_service()
    backends = service.backends()
    
    result = []
    for backend in backends:
        status = backend.status()
        if operational_only and not status.operational:
            continue
            
        result.append({
            "name": backend.name,
            "qubits": backend.num_qubits,
            "operational": status.operational,
            "pending_jobs": status.pending_jobs,
            "status_msg": status.status_msg
        })
    
    return sorted(result, key=lambda x: x["pending_jobs"])


if __name__ == "__main__":
    # Quick test of simulator
    print("Testing local simulator...")
    
    # Create a simple Bell state circuit
    qc = QuantumCircuit(2, 2)
    qc.h(0)
    qc.cx(0, 1)
    qc.measure([0, 1], [0, 1])
    
    print(f"\nCircuit:\n{qc}")
    
    # Run on simulator
    counts = run_circuit(qc, use_simulator=True, shots=1000)
    print(f"\nResults (1000 shots):")
    for state, count in sorted(counts.items()):
        print(f"  |{state}⟩: {count} ({count/10:.1f}%)")

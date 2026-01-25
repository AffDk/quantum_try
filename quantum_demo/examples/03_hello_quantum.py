#!/usr/bin/env python
"""
03_hello_quantum.py - Running on Real Quantum Hardware

This example demonstrates running a quantum circuit on REAL IBM Quantum
hardware - an actual quantum computer in the cloud!

Part of User Story 1 (P1): Real Hardware Execution
"As a developer, I want to run a simple quantum circuit on real IBM
quantum hardware so that I can see how quantum computers work."

⚠️ PREREQUISITES:
─────────────────────────────────────────────────────────────────────────
Before running this example, you need IBM Quantum credentials:

1. Create account: https://quantum.ibm.com
2. Get your API token from the Account settings page
3. Set the environment variable:
   
   Linux/macOS: export IBM_QUANTUM_TOKEN='your-token-here'
   Windows:     set IBM_QUANTUM_TOKEN=your-token-here
   
   Or save credentials permanently:
   python -c "from qiskit_ibm_runtime import QiskitRuntimeService; \
              QiskitRuntimeService.save_account(channel='ibm_quantum_platform', \
              token='your-token')"

What Happens on Real Hardware?
─────────────────────────────────────────────────────────────────────────
When you run on a real quantum computer:

1. Your circuit is compiled for the specific hardware
2. It's queued with other jobs (free tier may have wait times)
3. The circuit runs on actual superconducting qubits
4. Results may differ from simulation due to:
   - Decoherence (qubits losing their quantum state)
   - Gate errors (imperfect operations)
   - Measurement errors

This is what makes quantum computing research exciting - real hardware
is noisy and challenging to work with!

Usage:
    python quantum_demo/examples/03_hello_quantum.py

Expected Output:
    Similar to simulator but with some noise - you might see small
    amounts of |01⟩ and |10⟩ in a Bell state due to hardware errors.
"""

import sys
from typing import Optional

from qiskit import QuantumCircuit
from quantum_demo.utils.credentials import validate_credentials, check_credential_setup
from quantum_demo.utils.backends import get_backend, run_circuit, list_available_backends
from quantum_demo.utils.visualization import plot_results, plot_comparison, display_counts_table


def create_hello_quantum_circuit() -> QuantumCircuit:
    """
    Create a simple circuit for hardware demonstration.
    
    We use a Bell state circuit because:
    1. It's simple (only 2 gates)
    2. It demonstrates quantum phenomena (superposition + entanglement)
    3. It's easy to verify results (should only see 00 and 11)
    
    Returns:
        QuantumCircuit: A Bell state circuit
    """
    circuit = QuantumCircuit(2, 2, name="Hello Quantum")
    
    # Create Bell state
    circuit.h(0)      # Hadamard on qubit 0
    circuit.cx(0, 1)  # CNOT: qubit 0 controls qubit 1
    
    # Measure both qubits
    circuit.measure([0, 1], [0, 1])
    
    return circuit


def check_prerequisites() -> bool:
    """
    Check if IBM Quantum credentials are configured.
    
    Returns:
        bool: True if credentials are valid
    """
    print("Checking IBM Quantum credentials...")
    print("-" * 40)
    
    status = check_credential_setup()
    
    if status["env_token_set"]:
        print(f"  ✓ Environment variable IBM_QUANTUM_TOKEN is set")
    else:
        print(f"  ○ Environment variable not set")
    
    if status["saved_credentials"]:
        print(f"  ✓ Saved credentials found")
    else:
        print(f"  ○ No saved credentials")
    
    if status["connection_successful"]:
        print(f"  ✓ Connection successful!")
        print(f"    Available backends: {status['available_backends']}")
        return True
    else:
        print(f"  ✗ Connection failed: {status['error']}")
        return False


def show_available_backends():
    """Display available IBM Quantum backends."""
    print("\nAvailable IBM Quantum backends:")
    print("-" * 40)
    
    try:
        backends = list_available_backends(operational_only=True)
        
        if not backends:
            print("  No operational backends available.")
            return
        
        # Show top 5 by queue length
        for backend in backends[:5]:
            print(f"  {backend['name']:20} | "
                  f"{backend['qubits']:3} qubits | "
                  f"Queue: {backend['pending_jobs']}")
        
        if len(backends) > 5:
            print(f"  ... and {len(backends) - 5} more")
            
    except Exception as e:
        print(f"  Error listing backends: {e}")


def run_on_simulator(circuit: QuantumCircuit, shots: int = 1024) -> dict:
    """Run circuit on local simulator for comparison."""
    print("\n" + "=" * 60)
    print("  RUNNING ON SIMULATOR (baseline)")
    print("=" * 60)
    
    counts = run_circuit(circuit, shots=shots, use_simulator=True)
    
    print("\nSimulator Results:")
    print(display_counts_table(counts))
    
    return counts


def run_on_hardware(circuit: QuantumCircuit, shots: int = 1024) -> Optional[dict]:
    """
    Run circuit on real IBM Quantum hardware.
    
    Args:
        circuit: The quantum circuit to run
        shots: Number of repetitions
        
    Returns:
        dict: Measurement counts, or None if failed
    """
    print("\n" + "=" * 60)
    print("  RUNNING ON REAL QUANTUM HARDWARE")
    print("=" * 60)
    
    try:
        from qiskit_ibm_runtime import QiskitRuntimeService, SamplerV2
        from qiskit.transpiler.preset_passmanagers import generate_preset_pass_manager
        from quantum_demo.utils.credentials import get_quantum_service
        
        # Get service and backend
        print("\nSelecting least busy backend...")
        service = get_quantum_service()
        backend = service.least_busy(operational=True, simulator=False)
        print(f"  Selected: {backend.name}")
        print(f"  Qubits: {backend.num_qubits}")
        
        # Check queue status
        status = backend.status()
        print(f"  Queue: {status.pending_jobs} pending jobs")
        
        if status.pending_jobs > 50:
            print(f"\n  ⚠️ Warning: Long queue ({status.pending_jobs} jobs)")
            print("  Your job may take a while to complete.")
        
        # Transpile circuit for hardware
        print(f"\nTranspiling circuit for {backend.name}...")
        pm = generate_preset_pass_manager(backend=backend, optimization_level=1)
        transpiled = pm.run(circuit)
        
        # Run the circuit
        print(f"Submitting job ({shots} shots)...")
        print("  This may take several minutes...")
        
        sampler = SamplerV2(backend)
        job = sampler.run([transpiled], shots=shots)
        print(f"  Job ID: {job.job_id()}")
        
        result = job.result()
        counts = result[0].data.c.get_counts()
        
        print("\n✓ Job completed!")
        print("\nHardware Results:")
        print(display_counts_table(counts))
        
        return counts
        
    except Exception as e:
        print(f"\n✗ Hardware execution failed: {e}")
        return None


def analyze_results(sim_counts: dict, hw_counts: Optional[dict]):
    """Analyze and compare simulator vs hardware results."""
    print("\n" + "=" * 60)
    print("  ANALYSIS")
    print("=" * 60)
    
    print("\nSimulator Results:")
    sim_total = sum(sim_counts.values())
    for state in sorted(sim_counts.keys()):
        count = sim_counts[state]
        print(f"  |{state}⟩: {count:4d} ({count/sim_total:.1%})")
    
    if hw_counts:
        print("\nHardware Results:")
        hw_total = sum(hw_counts.values())
        for state in sorted(hw_counts.keys()):
            count = hw_counts[state]
            print(f"  |{state}⟩: {count:4d} ({count/hw_total:.1%})")
        
        # Compare
        print("\nComparison:")
        print("-" * 40)
        
        # Calculate error rate (non-correlated states in Bell state)
        sim_errors = sim_counts.get('01', 0) + sim_counts.get('10', 0)
        hw_errors = hw_counts.get('01', 0) + hw_counts.get('10', 0)
        
        sim_error_rate = sim_errors / sim_total if sim_total > 0 else 0
        hw_error_rate = hw_errors / hw_total if hw_total > 0 else 0
        
        print(f"  Simulator error rate: {sim_error_rate:.1%}")
        print(f"  Hardware error rate:  {hw_error_rate:.1%}")
        
        if hw_error_rate > 0.05:
            print("\n  Note: Hardware errors are expected!")
            print("  Real quantum computers are noisy devices.")
            print("  Error rates of 1-10% are typical for current hardware.")
    else:
        print("\n  Hardware results not available.")


def main():
    """Main entry point for the hardware demo."""
    print("=" * 60)
    print("  HELLO QUANTUM - Real Hardware Demo")
    print("=" * 60)
    print()
    
    # Check prerequisites
    if not check_prerequisites():
        print("\n" + "=" * 60)
        print("  CREDENTIALS NOT CONFIGURED")
        print("=" * 60)
        print()
        print("To run on real hardware, please set up credentials:")
        print()
        print("1. Create account: https://quantum.ibm.com")
        print("2. Get your API token from Account settings")
        print("3. Set environment variable:")
        print("   export IBM_QUANTUM_TOKEN='your-token-here'")
        print()
        print("Alternatively, run with --simulator for local simulation only.")
        print("=" * 60)
        return 1
    
    # Show available backends
    show_available_backends()
    
    # Create the circuit
    print("\nCreating circuit...")
    circuit = create_hello_quantum_circuit()
    print(f"\n{circuit}")
    
    # Run on simulator first
    sim_counts = run_on_simulator(circuit)
    
    # Run on hardware
    print("\nProceed with hardware execution? This may take several minutes.")
    print("(Press Ctrl+C to skip)")
    
    try:
        hw_counts = run_on_hardware(circuit)
    except KeyboardInterrupt:
        print("\nSkipped hardware execution.")
        hw_counts = None
    
    # Analyze results
    analyze_results(sim_counts, hw_counts)
    
    # Visualize comparison
    if hw_counts:
        print("\nGenerating comparison visualization...")
        fig = plot_comparison(
            [sim_counts, hw_counts],
            labels=['Simulator', 'Hardware'],
            title='Bell State: Simulator vs Real Hardware'
        )
        
        try:
            import matplotlib.pyplot as plt
            plt.show()
        except Exception:
            print("(Visualization requires a display)")
    
    print("\n" + "=" * 60)
    print("  DEMO COMPLETE")
    print("=" * 60)
    print()
    print("What you've learned:")
    print("  1. How to submit circuits to real quantum hardware")
    print("  2. Real hardware has errors (noise, decoherence)")
    print("  3. Simulators are useful for development and testing")
    print()
    print("Next steps:")
    print("  - Try different circuits")
    print("  - Explore error mitigation techniques")
    print("  - Learn about quantum error correction")
    
    return 0


if __name__ == "__main__":
    # Check for simulator-only mode
    if "--simulator" in sys.argv or "-s" in sys.argv:
        print("Running in simulator-only mode...")
        circuit = create_hello_quantum_circuit()
        counts = run_on_simulator(circuit)
        
        print("\nGenerating visualization...")
        fig = plot_results(counts, title="Hello Quantum (Simulator)")
        
        try:
            import matplotlib.pyplot as plt
            plt.show()
        except Exception:
            pass
    else:
        sys.exit(main())

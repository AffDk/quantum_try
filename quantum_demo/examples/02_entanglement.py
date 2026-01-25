#!/usr/bin/env python
"""
02_entanglement.py - Demonstrating Quantum Entanglement

This example demonstrates one of the most fascinating phenomena in quantum
mechanics: ENTANGLEMENT.

Part of User Story 2 (P2): Local Simulation
"As a developer, I want to run quantum circuits on a local simulator
so that I can learn without needing cloud access."

What is Entanglement?
─────────────────────────────────────────────────────────────────────────
Entanglement is a quantum correlation between particles that has no
classical equivalent. When two qubits are entangled:

• Measuring one qubit INSTANTLY affects the state of the other
• This correlation persists regardless of distance
• Einstein called it "spooky action at a distance"

The Bell State (|Φ+⟩):
    |Φ+⟩ = (|00⟩ + |11⟩) / √2
    
    When you measure:
    • 50% chance of getting |00⟩ (both qubits are 0)
    • 50% chance of getting |11⟩ (both qubits are 1)
    • 0% chance of |01⟩ or |10⟩!
    
    The qubits are perfectly correlated - if one is 0, the other is always 0.

Creating Entanglement:
    1. Apply Hadamard to qubit 0: |00⟩ → (|00⟩ + |10⟩) / √2
    2. Apply CNOT (control=0, target=1): → (|00⟩ + |11⟩) / √2 = |Φ+⟩

Usage:
    python quantum_demo/examples/02_entanglement.py

Expected Output:
    A histogram showing approximately 50% |00⟩ and 50% |11⟩ measurements.
    Crucially, you should NEVER see |01⟩ or |10⟩!
"""

from qiskit import QuantumCircuit
from quantum_demo.utils.backends import run_circuit
from quantum_demo.utils.visualization import plot_results, display_counts_table, plot_comparison
from quantum_demo.utils.credentials import check_credential_setup, get_quantum_service


def create_bell_state_circuit() -> QuantumCircuit:
    """
    Create a Bell state circuit (maximally entangled pair).
    
    This creates the |Φ+⟩ Bell state:
        |Φ+⟩ = (|00⟩ + |11⟩) / √2
    
    Returns:
        QuantumCircuit: Bell state preparation circuit
    """
    # Create circuit with 2 qubits and 2 classical bits
    circuit = QuantumCircuit(2, 2, name="Bell State")
    
    # Step 1: Apply Hadamard to qubit 0
    # |00⟩ → (|00⟩ + |10⟩) / √2
    circuit.h(0)
    
    # Step 2: Apply CNOT with qubit 0 as control, qubit 1 as target
    # (|00⟩ + |10⟩) / √2 → (|00⟩ + |11⟩) / √2
    # When qubit 0 is |1⟩, qubit 1 gets flipped
    circuit.cx(0, 1)
    
    # Step 3: Measure both qubits
    circuit.measure([0, 1], [0, 1])
    
    return circuit


def run_demo(use_hardware=True):
    """Run the entanglement demonstration.
    
    Args:
        use_hardware: If True, run on IBM Quantum hardware (default).
                     Falls back to simulator if credentials unavailable.
    """
    print("=" * 60)
    print("  QUANTUM ENTANGLEMENT DEMO")
    print("=" * 60)
    print()
    
    # Create the circuit
    print("Creating Bell state circuit...")
    circuit = create_bell_state_circuit()
    
    # Display the circuit
    print("\nCircuit diagram:")
    print("-" * 40)
    print(circuit)
    print("-" * 40)
    print()
    
    # Explain what we're doing
    print("What this circuit does:")
    print("  1. Start with two qubits in |00⟩ state")
    print("  2. Apply Hadamard to qubit 0: |00⟩ → (|00⟩ + |10⟩)/√2")
    print("  3. Apply CNOT (q0→q1): → (|00⟩ + |11⟩)/√2 = |Φ+⟩")
    print("  4. Measure both qubits")
    print()
    print("  The qubits are now ENTANGLED!")
    print()
    
    # Check for IBM Quantum credentials
    hw_available = False
    if use_hardware:
        print("Checking IBM Quantum credentials...")
        status = check_credential_setup()
        hw_available = status.get("connection_successful", False)
        if hw_available:
            print("  ✓ IBM Quantum connected!")
        else:
            print("  ○ IBM Quantum not available, using simulator")
    
    # Run on simulator first (for baseline)
    print("\n" + "─" * 60)
    print("📱 SIMULATOR RUN (baseline)")
    print("─" * 60)
    print("Running on local simulator (1024 shots)...")
    sim_counts = run_circuit(circuit, shots=1024, use_simulator=True)
    print("\nSimulator Results:")
    print(display_counts_table(sim_counts))
    
    # Run on real hardware if available
    hw_counts = None
    if hw_available:
        print("\n" + "─" * 60)
        print("🔷 REAL HARDWARE RUN")
        print("─" * 60)
        try:
            service = get_quantum_service()
            backend = service.least_busy(operational=True, simulator=False)
            print(f"Selected backend: {backend.name}")
            print("Submitting job to IBM Quantum (may take 1-5 minutes)...")
            
            from qiskit_ibm_runtime import SamplerV2
            from qiskit.transpiler.preset_passmanagers import generate_preset_pass_manager
            
            # Transpile for the target backend
            pm = generate_preset_pass_manager(backend=backend, optimization_level=1)
            transpiled = pm.run(circuit)
            
            # Run on hardware
            sampler = SamplerV2(backend)
            job = sampler.run([transpiled], shots=1024)
            print(f"Job ID: {job.job_id()}")
            print("Waiting for results...")
            
            result = job.result()
            hw_counts = result[0].data.c.get_counts()
            
            print("\nHardware Results:")
            print(display_counts_table(hw_counts))
            
        except Exception as e:
            print(f"  ⚠ Hardware run failed: {e}")
            print("  Using simulator results only.")
    
    # Analysis
    print("\n" + "─" * 60)
    print("📊 ANALYSIS")
    print("─" * 60)
    
    counts = hw_counts if hw_counts else sim_counts
    source = "Hardware" if hw_counts else "Simulator"
    
    total = sum(counts.values())
    
    # Check for correlated states
    correlated = counts.get('00', 0) + counts.get('11', 0)
    uncorrelated = counts.get('01', 0) + counts.get('10', 0)
    
    print(f"\n{source} Results:")
    print(f"  Correlated results (|00⟩ + |11⟩): {correlated} ({correlated/total:.1%})")
    print(f"  Uncorrelated results (|01⟩ + |10⟩): {uncorrelated} ({uncorrelated/total:.1%})")
    print()
    
    if uncorrelated == 0:
        print("  ✓ PERFECT CORRELATION! No |01⟩ or |10⟩ observed.")
        print("    This is the signature of quantum entanglement.")
    elif hw_counts and uncorrelated > 0:
        fidelity = correlated / total
        print(f"  ✓ Hardware fidelity: {fidelity:.1%}")
        print(f"  Note: {uncorrelated} errors due to hardware noise - this is normal!")
    else:
        print(f"  Note: {uncorrelated} uncorrelated results due to noise/sampling.")
    
    # Key insight
    print()
    print("KEY INSIGHT:")
    print("-" * 40)
    print("  The two qubits are PERFECTLY CORRELATED.")
    print("  Whenever qubit 0 is measured as 0, qubit 1 is also 0.")
    print("  Whenever qubit 0 is measured as 1, qubit 1 is also 1.")
    print()
    print("  This correlation is instantaneous and persists")
    print("  regardless of the distance between qubits!")
    print()
    print("  This is NOT because the qubits 'decided' their values")
    print("  in advance. Bell's theorem proves the correlation is")
    print("  a genuinely quantum phenomenon with no classical analog.")
    
    if hw_counts:
        print()
        print("  🔷 You just ran on a REAL quantum computer!")
    
    print("=" * 60)
    
    # Show visualization
    print("\nGenerating histogram visualization...")
    if hw_counts:
        fig = plot_comparison(
            [sim_counts, hw_counts],
            labels=['Simulator', 'Hardware'],
            title="Bell State: Simulator vs Hardware"
        )
    else:
        fig = plot_results(
            sim_counts,
            title="Bell State |Φ+⟩: Quantum Entanglement",
            show_percentages=True
        )
    
    try:
        import matplotlib.pyplot as plt
        plt.show()
    except Exception:
        print("(Visualization requires a display. Run in a GUI environment.)")


def explain_cnot():
    """Print explanation of the CNOT gate."""
    print("""
╔══════════════════════════════════════════════════════════════════╗
║                     THE CNOT GATE (CX)                           ║
╠══════════════════════════════════════════════════════════════════╣
║                                                                   ║
║  CNOT (Controlled-NOT) is a 2-qubit gate that creates            ║
║  entanglement when combined with Hadamard.                        ║
║                                                                   ║
║  How it works:                                                   ║
║    Control qubit: If this is |1⟩, flip the target                ║
║    Target qubit:  Gets flipped when control is |1⟩               ║
║                                                                   ║
║  Truth table:                                                    ║
║    |00⟩ → |00⟩  (control=0, target unchanged)                   ║
║    |01⟩ → |01⟩  (control=0, target unchanged)                   ║
║    |10⟩ → |11⟩  (control=1, target FLIPPED: 0→1)                ║
║    |11⟩ → |10⟩  (control=1, target FLIPPED: 1→0)                ║
║                                                                   ║
║  Circuit notation:                                               ║
║         ┌───┐                                                    ║
║    q_0: ┤ H ├──●──                                               ║
║         └───┘  │                                                  ║
║              ┌─┴─┐                                                ║
║    q_1: ────┤ X ├──                                              ║
║              └───┘                                                ║
║                                                                   ║
║  The ● symbol is the control, the ⊕ (or X) is the target.       ║
║                                                                   ║
║  Key properties:                                                 ║
║  • CNOT² = I (self-inverse)                                      ║
║  • H + CNOT = Entanglement generator                             ║
║  • Universal gate when combined with single-qubit gates          ║
║                                                                   ║
╚══════════════════════════════════════════════════════════════════╝
""")


def explain_bell_states():
    """Print explanation of all Bell states."""
    print("""
╔══════════════════════════════════════════════════════════════════╗
║                     THE BELL STATES                              ║
╠══════════════════════════════════════════════════════════════════╣
║                                                                   ║
║  The Bell states are four maximally entangled 2-qubit states.    ║
║  They form an orthonormal basis called the "Bell basis".         ║
║                                                                   ║
║  The four Bell states:                                           ║
║                                                                   ║
║  |Φ+⟩ = (|00⟩ + |11⟩) / √2   ← "phi plus" (this demo)           ║
║  |Φ−⟩ = (|00⟩ − |11⟩) / √2   ← "phi minus"                      ║
║  |Ψ+⟩ = (|01⟩ + |10⟩) / √2   ← "psi plus"                       ║
║  |Ψ−⟩ = (|01⟩ − |10⟩) / √2   ← "psi minus" (singlet state)      ║
║                                                                   ║
║  Measurement correlations:                                       ║
║                                                                   ║
║    |Φ+⟩ and |Φ−⟩: Both qubits ALWAYS the same (00 or 11)        ║
║    |Ψ+⟩ and |Ψ−⟩: Both qubits ALWAYS opposite (01 or 10)        ║
║                                                                   ║
║  Applications:                                                   ║
║  • Quantum teleportation (using entanglement to "send" a qubit)  ║
║  • Superdense coding (2 classical bits via 1 qubit)              ║
║  • Quantum key distribution (secure communication)               ║
║  • Tests of quantum mechanics (Bell inequality violations)       ║
║                                                                   ║
╚══════════════════════════════════════════════════════════════════╝
""")


if __name__ == "__main__":
    explain_cnot()
    explain_bell_states()
    run_demo()

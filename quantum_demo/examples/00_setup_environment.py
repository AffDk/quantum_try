#!/usr/bin/env python
"""
00_setup_environment.py - Environment Setup and Verification

This script verifies that your environment is correctly configured to run
the quantum computing demos. Run this first to check everything works.

Part of User Story 3 (P3): Environment Setup
"As a first-time user, I want to set up my development environment and
verify basic connectivity so that I can follow along with the demos."

Usage:
    python quantum_demo/examples/00_setup_environment.py

Expected Output:
    ✓ Python version check
    ✓ Required packages installed
    ✓ Qiskit modules available
    ✓ Simulator working
    ✓ (Optional) IBM Quantum credentials configured
"""

import sys
from typing import Tuple


def check_python_version() -> Tuple[bool, str]:
    """Check Python version is 3.10+."""
    version = sys.version_info
    if version.major >= 3 and version.minor >= 10:
        return True, f"Python {version.major}.{version.minor}.{version.micro}"
    return False, f"Python {version.major}.{version.minor} (need 3.10+)"


def check_qiskit_installed() -> Tuple[bool, str]:
    """Check if Qiskit is installed and get version."""
    try:
        import qiskit
        return True, f"Qiskit {qiskit.__version__}"
    except ImportError:
        return False, "Qiskit not installed"


def check_qiskit_aer() -> Tuple[bool, str]:
    """Check if Qiskit Aer (simulator) is available."""
    try:
        from qiskit_aer import AerSimulator
        simulator = AerSimulator()
        return True, f"AerSimulator available ({simulator.name})"
    except ImportError:
        return False, "qiskit-aer not installed"


def check_qiskit_runtime() -> Tuple[bool, str]:
    """Check if IBM Quantum Runtime is available."""
    try:
        from qiskit_ibm_runtime import QiskitRuntimeService
        return True, "qiskit-ibm-runtime available"
    except ImportError:
        return False, "qiskit-ibm-runtime not installed"


def check_matplotlib() -> Tuple[bool, str]:
    """Check if matplotlib is available for visualization."""
    try:
        import matplotlib
        return True, f"matplotlib {matplotlib.__version__}"
    except ImportError:
        return False, "matplotlib not installed"


def check_numpy() -> Tuple[bool, str]:
    """Check if numpy is available."""
    try:
        import numpy
        return True, f"numpy {numpy.__version__}"
    except ImportError:
        return False, "numpy not installed"


def test_simulator() -> Tuple[bool, str]:
    """Test that the simulator can execute a simple circuit."""
    try:
        from qiskit import QuantumCircuit
        from qiskit_aer import AerSimulator
        
        # Create a simple circuit
        qc = QuantumCircuit(1, 1)
        qc.h(0)
        qc.measure(0, 0)
        
        # Run on simulator
        simulator = AerSimulator()
        job = simulator.run(qc, shots=10)
        result = job.result()
        counts = result.get_counts()
        
        return True, f"Simulator test passed (got {counts})"
    except Exception as e:
        return False, f"Simulator test failed: {e}"


def check_ibm_credentials() -> Tuple[bool, str]:
    """Check if IBM Quantum credentials are configured."""
    try:
        from quantum_demo.utils.credentials import check_credential_setup
        status = check_credential_setup()
        
        if status["connection_successful"]:
            return True, f"IBM Quantum connected ({status['available_backends']} backends)"
        elif status["env_token_set"]:
            return False, "Token set but connection failed"
        elif status["saved_credentials"]:
            return False, "Saved credentials but connection failed"
        else:
            return False, "No credentials configured (optional)"
    except ImportError:
        return False, "quantum_demo package not installed"
    except Exception as e:
        return False, f"Credential check failed: {e}"


def print_status(name: str, passed: bool, message: str):
    """Print a formatted status line."""
    icon = "✓" if passed else "✗"
    status = "PASS" if passed else "FAIL"
    color_start = "\033[92m" if passed else "\033[91m"
    color_end = "\033[0m"
    
    print(f"  {color_start}{icon}{color_end} [{status}] {name}")
    print(f"           {message}")


def main():
    """Run all environment checks."""
    print("=" * 60)
    print("  QUANTUM DEMO - ENVIRONMENT CHECK")
    print("=" * 60)
    print()
    
    all_passed = True
    optional_failed = False
    
    # Core checks (required)
    print("REQUIRED COMPONENTS:")
    print("-" * 40)
    
    checks = [
        ("Python Version", check_python_version),
        ("Qiskit Core", check_qiskit_installed),
        ("Qiskit Aer (Simulator)", check_qiskit_aer),
        ("Qiskit IBM Runtime", check_qiskit_runtime),
        ("NumPy", check_numpy),
        ("Matplotlib", check_matplotlib),
    ]
    
    for name, check_func in checks:
        passed, message = check_func()
        print_status(name, passed, message)
        if not passed:
            all_passed = False
    
    print()
    print("FUNCTIONALITY TESTS:")
    print("-" * 40)
    
    # Simulator test (required)
    passed, message = test_simulator()
    print_status("Simulator Execution", passed, message)
    if not passed:
        all_passed = False
    
    print()
    print("OPTIONAL COMPONENTS:")
    print("-" * 40)
    
    # IBM Quantum credentials (optional for local simulation)
    passed, message = check_ibm_credentials()
    print_status("IBM Quantum Credentials", passed, message)
    if not passed:
        optional_failed = True
    
    print()
    print("=" * 60)
    
    if all_passed:
        print("  ✓ ALL REQUIRED CHECKS PASSED!")
        print()
        print("  You're ready to run the quantum demos:")
        print("    python quantum_demo/examples/01_superposition.py")
        print("    python quantum_demo/examples/02_entanglement.py")
        
        if optional_failed:
            print()
            print("  Note: IBM Quantum credentials are not configured.")
            print("  You can still run simulations locally!")
            print()
            print("  To connect to real quantum hardware:")
            print("    1. Create account at https://quantum.ibm.com")
            print("    2. Copy your API token from Account settings")
            print("    3. Run: export IBM_QUANTUM_TOKEN='your-token'")
    else:
        print("  ✗ SOME CHECKS FAILED")
        print()
        print("  Please install missing dependencies:")
        print("    uv pip install qiskit qiskit-aer qiskit-ibm-runtime")
        print("    uv pip install matplotlib numpy")
        
        return 1
    
    print("=" * 60)
    return 0


if __name__ == "__main__":
    sys.exit(main())

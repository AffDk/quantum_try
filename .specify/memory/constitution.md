<!--
==========================================================================
SYNC IMPACT REPORT
==========================================================================
Version change: N/A → 1.0.0 (initial ratification)
Modified principles: None (initial version)
Added sections:
  - Core Principles (I-IV)
  - Technology Stack
  - Development Workflow
  - Governance
Removed sections: None
Templates requiring updates:
  - .specify/templates/plan-template.md ✅ compatible (Constitution Check aligned)
  - .specify/templates/spec-template.md ✅ compatible (requirements structure aligned)
  - .specify/templates/tasks-template.md ✅ compatible (testing focus aligned)
Follow-up TODOs: None
==========================================================================
-->

# QuantumToy Constitution

A demo/tutorial project for solving a quantum computing problem, focused on clarity, learning, and component-level functional testing.

## Core Principles

### I. Modular Components

- Every quantum concept (gates, circuits, simulators) MUST be implemented as a self-contained module.
- Modules MUST have clear, single responsibilities (e.g., `gates/`, `circuits/`, `simulator/`).
- Dependencies between modules MUST be explicit and minimal.
- **Rationale**: Modular design enables learners to understand each quantum concept in isolation before combining them.

### II. Educational Clarity

- Code MUST prioritize readability over performance optimization.
- Every module MUST include docstrings explaining the quantum concept it implements.
- Variable and function names MUST use standard quantum computing terminology (qubit, gate, amplitude, measurement).
- Complex quantum operations MUST include inline comments explaining the mathematics.
- **Rationale**: This is a learning-focused project; clarity enables understanding of quantum principles.

### III. Component Functional Testing

- Each module MUST have corresponding unit tests verifying its functional correctness.
- Tests MUST validate quantum operations produce expected state transformations.
- Test cases MUST include:
  - Known quantum states (|0⟩, |1⟩, superposition states)
  - Gate operations (Hadamard, Pauli-X/Y/Z, CNOT)
  - Measurement probability distributions
- Integration tests are NOT required for this demo project.
- **Rationale**: Testing validates quantum logic correctness without the overhead of full integration testing.

### IV. Simplicity First

- Start with the minimal viable implementation; extend only when needed.
- YAGNI (You Aren't Gonna Need It): Do not implement features beyond the demo scope.
- Avoid external dependencies where Python standard library suffices (exception: NumPy for numerical operations).
- **Rationale**: A toy example must remain approachable; complexity defeats the tutorial purpose.

### V. Security & Credential Protection (NON-NEGOTIABLE)

- API keys and tokens MUST NEVER be hardcoded in source files.
- Credentials MUST be loaded from environment variables or secure credential stores.
- All files containing potential secrets MUST be listed in `.gitignore`.
- Code reviews MUST verify no credentials are committed.
- Error messages MUST NOT expose sensitive information (tokens, keys, internal paths).
- **Forbidden patterns**:
  - `token="abc123"` or `api_key="..."` in any `.py` file
  - Credentials in config files tracked by git
  - Logging or printing token values
- **Required patterns**:
  - `os.environ.get("IBM_QUANTUM_TOKEN")` for credential access
  - `QiskitRuntimeService.save_account()` for persistent storage (writes to `~/.qiskit/`)
- **Rationale**: Leaked API keys can be exploited; security habits must be established from the start.

## Technology Stack

- **Language**: Python 3.10+
- **Quantum Framework**: Qiskit (IBM's open-source SDK for quantum computing)
- **Numerical Library**: NumPy (for matrix/vector operations)
- **Testing Framework**: pytest
- **Package Manager**: uv (fast Python package manager)
- **Documentation**: Docstrings (Google style) + README.md
- **Rationale**: Qiskit provides free access to real IBM Quantum hardware, which is essential for demonstrating that quantum computing is real and accessible.

## Development Workflow

1. **Concept First**: Define the quantum concept to implement (e.g., "Hadamard gate").
2. **Test Skeleton**: Write test cases for expected behavior before implementation.
3. **Implement**: Build the component to pass tests.
4. **Document**: Add docstrings and update README with usage examples.
5. **Verify**: Run `pytest` to confirm all component tests pass.

## Governance

- This constitution defines the non-negotiable rules for the QuantumToy project.
- All code contributions MUST comply with the principles above.
- Amendments to this constitution require:
  1. Documented rationale for the change.
  2. Version increment following semantic versioning (MAJOR.MINOR.PATCH).
  3. Update to the "Last Amended" date.
- For runtime development guidance, refer to project README.md.

**Version**: 1.0.0 | **Ratified**: 2026-01-20 | **Last Amended**: 2026-01-20

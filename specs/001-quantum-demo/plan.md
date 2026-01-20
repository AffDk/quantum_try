# Implementation Plan: Quantum Computing Demo

**Branch**: `001-quantum-demo` | **Date**: 2026-01-20 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `/specs/001-quantum-demo/spec.md`

## Summary

Build a beginner-friendly quantum computing demo that connects to IBM Quantum's free tier hardware, demonstrating superposition and entanglement with step-by-step tutorials. Uses Python with Qiskit SDK, managed via `uv` for fast environment setup. Includes local simulator fallback for offline learning and comprehensive documentation explaining quantum concepts.

## Technical Context

**Language/Version**: Python 3.10+  
**Primary Dependencies**: qiskit, qiskit-ibm-runtime, matplotlib, numpy  
**Storage**: N/A (no persistent storage needed)  
**Testing**: pytest (component-level functional tests only per constitution)  
**Target Platform**: Windows/macOS/Linux desktop (command-line scripts)  
**Project Type**: single (simple tutorial project)  
**Performance Goals**: N/A (demo project, not performance-critical)  
**Constraints**: Must work with IBM Quantum free tier limits; offline simulation required  
**Scale/Scope**: Single user tutorial; 3 example scripts; <500 LOC

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

### Pre-Phase 0 Check

| Principle | Status | Evidence |
|-----------|--------|----------|
| **I. Modular Components** | ✅ PASS | Examples organized as separate scripts; shared utilities in `quantum_demo/utils/` |
| **II. Educational Clarity** | ✅ PASS | All code prioritizes readability; inline comments explain quantum concepts |
| **III. Component Functional Testing** | ✅ PASS | Unit tests for quantum utilities; no integration tests required |
| **IV. Simplicity First** | ✅ PASS | Minimal dependencies (Qiskit + visualization); no over-engineering |

**Gate Result**: ✅ All principles satisfied — proceed to Phase 0

### Post-Phase 1 Re-Check

| Principle | Status | Evidence |
|-----------|--------|----------|
| **I. Modular Components** | ✅ PASS | `utils/`, `concepts/`, `examples/` are self-contained; data-model.md defines clear entity boundaries |
| **II. Educational Clarity** | ✅ PASS | Glossary created; quickstart.md explains concepts step-by-step; all contracts include examples |
| **III. Component Functional Testing** | ✅ PASS | Tests planned in `tests/unit/` for qubit, gates, circuit, visualization modules |
| **IV. Simplicity First** | ✅ PASS | Only 4 dependencies (qiskit, qiskit-ibm-runtime, matplotlib, numpy); <500 LOC target |
| **V. Security & Credential Protection** | ✅ PASS | Credentials via `os.environ.get()`; `.gitignore` excludes secrets; contracts enforce secure patterns |

**Post-Design Gate Result**: ✅ All principles still satisfied — ready for Phase 2 (tasks)

## Security Compliance

### Credential Handling Requirements

| Requirement | Implementation | Status |
|-------------|----------------|--------|
| No hardcoded API keys | All examples use `os.environ.get("IBM_QUANTUM_TOKEN")` | ✅ |
| Secure credential storage | `QiskitRuntimeService.save_account()` writes to `~/.qiskit/` (outside repo) | ✅ |
| Git protection | `.gitignore` includes `*.env`, `.qiskit/`, `*secret*`, `*token*` patterns | ✅ |
| Error message safety | Credentials never printed; errors show generic messages | ✅ |
| Documentation | Quickstart warns against hardcoding; shows secure patterns | ✅ |
| Security contract | [contracts/security-credentials.md](contracts/security-credentials.md) documents all patterns | ✅ |

### Forbidden Patterns (Pre-Commit Check)

The following patterns MUST NOT appear in any committed `.py` file:

```python
# ❌ FORBIDDEN - hardcoded credentials
token = "your-token-here"
api_key = "abc123"
QiskitRuntimeService(token="...")  # inline token

# ❌ FORBIDDEN - logging credentials
print(f"Token: {token}")
logger.info(f"Using API key: {api_key}")
```

### Required Patterns (Enforced)

```python
# ✅ REQUIRED - environment variable
import os
token = os.environ.get("IBM_QUANTUM_TOKEN")
if not token:
    raise ValueError("IBM_QUANTUM_TOKEN environment variable not set")

# ✅ REQUIRED - secure error handling
except IBMNotAuthorizedError:
    print("❌ Authentication failed. Please check your API token.")
    # DO NOT print the actual token value
```

## Project Structure

### Documentation (this feature)

```text
specs/001-quantum-demo/
├── plan.md              # This file
├── research.md          # Phase 0: IBM Quantum setup research
├── data-model.md        # Phase 1: Quantum entities and states
├── quickstart.md        # Phase 1: Getting started guide
├── contracts/           # Phase 1: API patterns for Qiskit usage
└── tasks.md             # Phase 2: Implementation tasks
```

### Source Code (repository root)

```text
quantum_demo/
├── __init__.py
├── examples/
│   ├── __init__.py
│   ├── 01_superposition.py      # US2: Hadamard gate demo
│   ├── 02_entanglement.py       # US2: Bell state demo  
│   └── 03_hello_quantum.py      # US1: Real hardware demo
├── utils/
│   ├── __init__.py
│   ├── backends.py              # Backend selection (simulator/hardware)
│   ├── visualization.py         # Histogram plotting
│   └── credentials.py           # IBM Quantum token handling
└── concepts/
    ├── __init__.py
    ├── qubit.py                 # Qubit state representation
    ├── gates.py                 # Common quantum gates
    └── circuit.py               # Circuit builder utilities

tests/
└── unit/
    ├── test_qubit.py
    ├── test_gates.py
    ├── test_circuit.py
    └── test_visualization.py

docs/
├── glossary.md                  # FR-010: Quantum terms glossary
└── ibm_quantum_setup.md         # FR-001: Account setup guide

README.md                        # Project overview + quick start
pyproject.toml                   # uv/pip dependencies
```

**Structure Decision**: Single project structure with `quantum_demo/` as main package. Examples are standalone scripts users can run directly. Shared utilities in `utils/` and educational concept modules in `concepts/`.

## Complexity Tracking

> No constitution violations — this section left empty.

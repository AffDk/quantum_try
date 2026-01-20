# Tasks: Quantum Computing Demo

**Input**: Design documents from `/specs/001-quantum-demo/`
**Prerequisites**: plan.md ✅, spec.md ✅, research.md ✅, data-model.md ✅, contracts/ ✅

**Tests**: Component-level functional tests requested per constitution (Principle III).

**Organization**: Tasks are grouped by user story to enable independent implementation and testing.

## Format: `[ID] [P?] [Story?] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [ ] T001 Create project directory structure per plan.md layout
- [ ] T002 Create pyproject.toml with dependencies (qiskit, qiskit-ibm-runtime, matplotlib, numpy, pytest)
- [ ] T003 [P] Create quantum_demo/__init__.py with package metadata
- [ ] T004 [P] Create quantum_demo/examples/__init__.py
- [ ] T005 [P] Create quantum_demo/utils/__init__.py
- [ ] T006 [P] Create quantum_demo/concepts/__init__.py
- [ ] T007 [P] Create tests/unit/__init__.py

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

### Security & Credentials (FR-009)

- [ ] T008 Implement secure credential loading in quantum_demo/utils/credentials.py per security-credentials.md Contract 1
- [ ] T009 Implement quantum service initialization in quantum_demo/utils/credentials.py per security-credentials.md Contract 2
- [ ] T010 [P] Write unit tests for credentials module in tests/unit/test_credentials.py

### Backend Selection (FR-002, FR-003)

- [ ] T011 Implement backend selection (simulator/hardware) in quantum_demo/utils/backends.py per qiskit-patterns.md Contracts 4-5
- [ ] T012 Implement hardware fallback logic in quantum_demo/utils/backends.py per research.md Error Handling Strategy
- [ ] T013 [P] Write unit tests for backends module in tests/unit/test_backends.py

### Visualization (FR-006)

- [ ] T014 Implement histogram plotting in quantum_demo/utils/visualization.py per qiskit-patterns.md Contract 6
- [ ] T015 [P] Write unit tests for visualization module in tests/unit/test_visualization.py

### Concept Modules (Educational Foundation)

- [ ] T016 [P] Implement qubit state representation in quantum_demo/concepts/qubit.py per data-model.md Entity 1
- [ ] T017 [P] Implement common quantum gates in quantum_demo/concepts/gates.py per data-model.md Entity 2
- [ ] T018 Implement circuit builder utilities in quantum_demo/concepts/circuit.py per data-model.md Entity 3
- [ ] T019 [P] Write unit tests for qubit module in tests/unit/test_qubit.py
- [ ] T020 [P] Write unit tests for gates module in tests/unit/test_gates.py
- [ ] T021 Write unit tests for circuit module in tests/unit/test_circuit.py

**Checkpoint**: Foundation ready — all utilities and concept modules available for examples

---

## Phase 3: User Story 3 - Environment Setup (Priority: P3)

**Goal**: Enable users to quickly set up a Python development environment with uv and all dependencies (FR-007)

**Independent Test**: Run `uv venv && uv pip install -e ".[dev]" && python -c "import qiskit"` on fresh clone

> **Note**: This is P3 but implemented first because it's a prerequisite for running anything

### Implementation for User Story 3

- [ ] T022 [US3] Update README.md with quick start instructions (uv venv, activate, install)
- [ ] T023 [US3] Verify pyproject.toml has all optional dev dependencies (pytest)
- [ ] T024 [US3] Add Python version requirement (>=3.10) to pyproject.toml

**Checkpoint**: Environment can be set up in <2 minutes (SC-004)

---

## Phase 4: User Story 2 - Local Simulation (Priority: P2) 

**Goal**: Enable users to understand quantum concepts through local simulation without IBM account (FR-003, FR-004, FR-005)

**Independent Test**: Run `python quantum_demo/examples/01_superposition.py` without IBM credentials

### Tests for User Story 2

- [ ] T025 [P] [US2] Write functional test for superposition example in tests/unit/test_examples.py
- [ ] T026 [P] [US2] Write functional test for entanglement example in tests/unit/test_examples.py

### Implementation for User Story 2

- [ ] T027 [US2] Create superposition example in quantum_demo/examples/01_superposition.py with inline comments explaining Hadamard gate
- [ ] T028 [US2] Create entanglement example in quantum_demo/examples/02_entanglement.py with inline comments explaining Bell states
- [ ] T029 [US2] Add educational docstrings to both examples explaining quantum concepts in plain English
- [ ] T030 [US2] Ensure examples display circuit diagram and measurement histogram

**Checkpoint**: Users can run simulations offline and understand concepts (SC-005, SC-003)

---

## Phase 5: User Story 1 - Real Hardware (Priority: P1) 🎯 MVP

**Goal**: Enable users to run quantum circuits on real IBM Quantum hardware (FR-001, FR-002, FR-008)

**Independent Test**: Run `python quantum_demo/examples/03_hello_quantum.py` with valid IBM_QUANTUM_TOKEN

### Tests for User Story 1

- [ ] T031 [P] [US1] Write mock test for hello_quantum example in tests/unit/test_examples.py (mocks IBM connection)

### Implementation for User Story 1

- [ ] T032 [US1] Create hello quantum example in quantum_demo/examples/03_hello_quantum.py with hardware execution
- [ ] T033 [US1] Add graceful fallback to simulator when hardware unavailable in 03_hello_quantum.py
- [ ] T034 [US1] Add progress indicators (queue position, running status) to 03_hello_quantum.py
- [ ] T035 [US1] Add inline comments explaining the "wow factor" of running on real hardware
- [ ] T036 [US1] Ensure secure credential handling per security-credentials.md Contract 3 (no token in errors)

**Checkpoint**: Users can run on real hardware in <30 minutes from start (SC-001)

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

### Documentation (FR-001, FR-010)

- [ ] T037 [P] Verify docs/glossary.md covers all quantum terms used in examples
- [ ] T038 [P] Verify docs/ibm_quantum_setup.md has complete account creation steps
- [ ] T039 Update README.md with links to all documentation and examples

### Code Quality

- [ ] T040 [P] Add type hints to all public functions in quantum_demo/utils/
- [ ] T041 [P] Add type hints to all public functions in quantum_demo/concepts/
- [ ] T042 Verify all docstrings follow Google style format

### Final Validation

- [ ] T043 Run all tests with pytest and verify 100% pass rate
- [ ] T044 Validate quickstart.md instructions work on fresh environment
- [ ] T045 Verify .gitignore blocks all credential patterns (test with `git status`)

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies — can start immediately
- **Foundational (Phase 2)**: Depends on Setup — BLOCKS all user stories
- **User Story 3 (Phase 3)**: Depends on Setup only (environment setup)
- **User Story 2 (Phase 4)**: Depends on Foundational (uses backends.py, visualization.py)
- **User Story 1 (Phase 5)**: Depends on Foundational AND User Story 2 (builds on simulation examples)
- **Polish (Phase 6)**: Depends on all user stories being complete

### User Story Dependencies

```
Setup (Phase 1)
    │
    ├──► User Story 3 (Environment) ──► Can validate independently
    │
    ▼
Foundational (Phase 2)
    │
    ├──► User Story 2 (Simulation) ──► Can validate independently
    │           │
    │           ▼
    └──► User Story 1 (Hardware) ──► Can validate independently
                │
                ▼
         Polish (Phase 6)
```

### Parallel Opportunities

**Phase 1 (all [P] tasks):**
```
T003, T004, T005, T006, T007  → run in parallel (different __init__.py files)
```

**Phase 2 (within groups):**
```
T010, T013, T015  → run in parallel (different test files)
T016, T017        → run in parallel (different concept modules)
T019, T020        → run in parallel (different test files)
```

**Phase 4 (User Story 2):**
```
T025, T026  → run in parallel (different test functions)
T027, T028  → run in parallel (different example files)
```

**Phase 6 (Polish):**
```
T037, T038  → run in parallel (different doc files)
T040, T041  → run in parallel (different directories)
```

---

## Implementation Strategy

### MVP First (User Story 1 Focus)

Despite P1 priority, User Story 1 requires foundations from US2 and US3:

1. Complete Phase 1: Setup (T001-T007)
2. Complete Phase 3: US3 Environment (T022-T024) — users can install
3. Complete Phase 2: Foundational (T008-T021) — core modules ready
4. Complete Phase 4: US2 Simulation (T025-T030) — users can learn offline
5. Complete Phase 5: US1 Hardware (T031-T036) — **MVP COMPLETE**
6. Complete Phase 6: Polish (T037-T045) — production ready

### Suggested Commit Points

| After Task | Commit Message |
|------------|----------------|
| T007 | `feat: initialize project structure` |
| T021 | `feat: add foundational utilities and concept modules` |
| T024 | `feat: complete environment setup (US3)` |
| T030 | `feat: add simulation examples (US2)` |
| T036 | `feat: add hardware execution example (US1) - MVP complete` |
| T045 | `chore: polish and validation complete` |

---

## Summary

| Metric | Value |
|--------|-------|
| Total tasks | 45 |
| Setup tasks | 7 |
| Foundational tasks | 14 |
| User Story 3 tasks | 3 |
| User Story 2 tasks | 6 |
| User Story 1 tasks | 6 |
| Polish tasks | 9 |
| Parallel opportunities | 22 tasks marked [P] |
| Test tasks | 9 |
| MVP completion | After T036 |

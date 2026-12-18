# ML-KEM-768 | Post-Quantum Cryptography

A university practical research project exploring **ML-KEM-768 (Module-Lattice-Based Key-Encapsulation Mechanism)**, a post-quantum cryptographic algorithm designed to establish secure shared secrets between two parties.

The project focuses on understanding the algorithm's mathematical foundations, exploring its internal workflow, and demonstrating its main cryptographic operations through Python.

## Project Objectives

- Research and understand the principles of post-quantum cryptography.
- Explore the mathematical foundations of ML-KEM, including Module-LWE.
- Understand the internal workflow of Key Generation, Encapsulation, and Decapsulation.
- Demonstrate secure shared-secret establishment using Python.
- Test the algorithm's behavior under normal and modified communication scenarios.

## Technologies & Tools

- **Python** – Programming language.
- **pykyber** – Python library used to perform ML-KEM-768 operations.
- **FIPS 203** – Official standard for Module-Lattice-Based Key-Encapsulation Mechanism.

## Core Operations

1. **Key Generation:** Generates a public key and a corresponding private key.
2. **Encapsulation:** Uses the recipient's public key to generate a ciphertext and a shared secret.
3. **Decapsulation:** Uses the recipient's private key to recover the shared secret.
4. **Shared Secret Verification:** Checks whether both parties have successfully established the same shared secret.

## Project Structure

```text
ML-KEM-768/
│
├── kem.py       # Core ML-KEM operations
├── main.py      # Main application workflow
├── tests.py     # Test cases
└── README.md    # Project documentation
```

## Installation

Make sure Python is installed, then install the required dependency:

```bash
py -m pip install pykyber==2.0.0
```

## Running the Project

Execute the main program:

```bash
py main.py
```

## Running Tests

Run the test suite using:

```bash
py -m unittest -v tests.py
```

## Test Scenarios

The project includes three test scenarios to examine the algorithm's behavior:

| Test Case | Description |
|---|---|
| Normal Communication | Verifies that both parties generate matching shared secrets. |
| Modified Ciphertext | Examines the algorithm's behavior when the ciphertext is modified. |
| Wrong Private Key | Tests decapsulation using an incorrect private key. |

## Expected Results

For the ML-KEM-768 parameter set:

| Component | Expected Size |
|---|---:|
| Encapsulation Key (Public Key) | 1184 bytes |
| Ciphertext | 1088 bytes |
| Shared Secret | 32 bytes |

All three test scenarios are expected to pass according to the implemented test logic.

## Implementation Approach

This project uses the `pykyber` Python library to perform the ML-KEM-768 cryptographic operations.

Rather than implementing the entire algorithm from scratch, the project focuses on independent research, understanding the mathematical concepts and internal workflow, and applying the library to demonstrate and test the algorithm's behavior.

This approach allowed us to focus on both the theoretical foundations and practical application of post-quantum cryptography.

## Academic Context

Developed as a university practical research project to explore and understand ML-KEM-768, its mathematical foundations, internal operations, and practical behavior.

**The project combines theoretical research, technical explanation, Python implementation, and experimental testing.**

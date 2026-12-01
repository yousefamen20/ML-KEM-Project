# ML-KEM-768 Project

## Overview
This project demonstrates the implementation and testing of ML-KEM-768 (Module-Lattice-Based Key-Encapsulation Mechanism) using Python.

## Technologies
- Python
- pykyber 2.0.0

## Main Operations
1. Key Generation
2. Encapsulation
3. Decapsulation
4. Shared Secret Verification

## Project Structure
- `kem.py`: ML-KEM operations.
- `main.py`: Runs the complete ML-KEM workflow.
- `tests.py`: Tests the algorithm's behavior.

## Installation

Install the required library:

```bash
py -m pip install pykyber==2.0.0
```

## Run the Project

```bash
py main.py
```

## Run Tests

```bash
py -m unittest -v tests.py
```

## Test Cases
- Normal Communication
- Modified Ciphertext
- Wrong Private Key

## Expected Results
- Public Key: 1184 bytes
- Ciphertext: 1088 bytes
- Shared Secret: 32 bytes
- All three test cases should pass.

## Implementation Note
<<<<<<< HEAD
This project uses the `pykyber` library to perform ML-KEM-768 operations. It is a library-based implementation, not a from-scratch implementation of the mathematical algorithm.
=======
This project uses the `pykyber` library to perform ML-KEM-768 operations. It is a library-based implementation, not a from-scratch implementation of the mathematical algorithm.
>>>>>>> 5f76dcaf4ae11346a97628fe98c20a2858b8b908

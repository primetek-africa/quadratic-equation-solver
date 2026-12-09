# Quadratic Equation Solver

**PrimeTek Africa – CodeCamp Academy**  
**Program:** Advanced Full-Stack Software Development  
**Module:** Programming Foundations  
**Project:** Quadratic Equation Solver  
**Instructor:** Cristian Camilo Cortes Ortiz

---

## Overview

The Quadratic Equation Solver is an educational Python project developed to demonstrate fundamental software engineering practices through the implementation of a mathematical problem.

The application solves quadratic equations of the form:

\[
ax^2 + bx + c = 0
\]

It applies Object-Oriented Programming (OOP) principles, input validation, exception handling, manual testing, automated unit testing with `pytest`, and Continuous Integration and Continuous Delivery (CI/CD) using GitHub Actions.

The project also demonstrates how to package a Python application and publish it to TestPyPI.

## Learning Objectives

By completing this project, students will learn how to:

- Apply Object-Oriented Programming principles in Python.
- Implement mathematical algorithms using Python.
- Validate input data and handle exceptions.
- Organize a Python project using a modular structure.
- Create and execute manual tests.
- Implement automated unit tests using `pytest`.
- Understand the importance of software testing.
- Configure automated workflows using GitHub Actions.
- Implement Continuous Integration (CI).
- Understand Continuous Delivery (CD).
- Build and distribute Python packages.
- Publish packages to TestPyPI using trusted publishing and OpenID Connect (OIDC).

## Mathematical Background

A quadratic equation has the following general form:

\[
ax^2 + bx + c = 0
\]

Where:

- `a` is the quadratic coefficient and must not be zero.
- `b` is the linear coefficient.
- `c` is the constant term.

The discriminant determines the nature of the roots:

\[
\Delta = b^2 - 4ac
\]

The solutions are calculated using the quadratic formula:

\[
x = \frac{-b \pm \sqrt{\Delta}}{2a}
\]

The application supports equations with real roots.

## Technologies

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| pytest | Automated unit testing |
| Git | Version control |
| GitHub | Repository hosting and collaboration |
| GitHub Actions | CI/CD automation |
| setuptools | Python package building |
| TestPyPI | Test package distribution |
| OIDC | Secure authentication for publishing |

## Getting Started

### Prerequisites

Make sure you have installed:

- Python 3.10 or higher.
- Git.
- A GitHub account.

Verify your Python installation:

```bash
python3 --version
```

### 1. Clone the Repository

```bash
git clone https://github.com/primetek-africa/quadratic-equation-solver.git
```

Navigate to the project directory:

```bash
cd quadratic-equation-solver
```

### 2. Create a Virtual Environment

```bash
python3 -m venv venv
```

Activate the environment.

**macOS / Linux:**

```bash
source venv/bin/activate
```

**Windows:**

```bash
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

Install the package-building tools:

```bash
pip install build
```

### 4. Run the Application

Execute the manual testing script:

```bash
python manual_test.py
```

### 5. Run Automated Tests

Execute the test suite:

```bash
pytest -v
```

## Testing Strategy

The project incorporates two testing approaches.

### Manual Testing

The `manual_test.py` script demonstrates how to execute the application and verify its behavior manually.

### Automated Unit Testing

The project uses `pytest` to validate the expected behavior of the `QuadraticEquation` class.

The test suite covers:

| Test Case | Expected Result |
|---|---|
| Two distinct real roots | Returns two different roots |
| One repeated real root | Returns the same root twice |
| Discriminant calculation | Returns the correct discriminant |
| Zero quadratic coefficient | Raises `ValueError` |
| Negative discriminant | Raises `ValueError` |

Run the tests:

```bash
pytest -v
```

## Continuous Integration (CI)

Continuous Integration is implemented using GitHub Actions.

The workflow is located at:

```text
.github/workflows/ci.yml
```

It automatically executes when code is pushed to the `main` branch or when a pull request targets `main`.

The CI pipeline performs the following operations:

1. Checks out the repository.
2. Configures the Python environment.
3. Installs project dependencies.
4. Executes automated tests using `pytest`.
5. Reports whether the tests pass or fail.

This process helps detect errors before changes are integrated into the main branch.

## Continuous Delivery (CD)

Continuous Delivery is implemented using a second GitHub Actions workflow:

```text
.github/workflows/cd.yml
```

The workflow is triggered when a new GitHub Release is published.

The delivery pipeline:

1. Checks out the repository.
2. Configures Python.
3. Installs the package-building dependencies.
4. Builds the Python distribution.
5. Publishes the package to TestPyPI.

### Trusted Publishing

The project uses Trusted Publishing through OpenID Connect (OIDC).

This approach allows GitHub Actions to authenticate with TestPyPI without storing a long-lived API token in GitHub Secrets.

The GitHub environment used for publishing is:

```text
testpypi
```

The release tag naming convention is:

```text
v1.0.0
```

## Building the Python Package Locally

To build the distribution files:

```bash
python -m build
```

The generated files will be available inside:

```text
dist/
```

The distribution typically contains:

- A source distribution (`.tar.gz`).
- A built distribution (`.whl`).

## Package Distribution

The project package is published to TestPyPI for educational and testing purposes.

**Package name:** `quadratic-equation-solver-demo`

**TestPyPI:**  
https://test.pypi.org/project/quadratic-equation-solver-demo/

TestPyPI is a testing environment for Python package distribution. It should not be confused with the official Python Package Index (PyPI).

## Key Software Engineering Concepts

This project demonstrates the practical application of:

- Object-Oriented Programming.
- Encapsulation and class design.
- Input validation.
- Exception handling.
- Modular programming.
- Unit testing.
- Test automation.
- Version control.
- Continuous Integration.
- Continuous Delivery.
- Python package distribution.
- Secure deployment authentication.

## Educational Context

This repository is part of the **PrimeTek Africa – CodeCamp Academy**, within the Advanced Full-Stack Software Development program.

The project is designed to help students understand that software development involves more than writing code. It also requires testing, automation, version control, packaging, and reliable delivery processes.

---

**PrimeTek Africa – CodeCamp Academy**  
*Advanced Full-Stack Software Development*  
*Programming Foundations*
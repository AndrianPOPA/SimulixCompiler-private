# SimuliX Compiler

[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/license-MIT-green)](LICENSE)
[![Flask](https://img.shields.io/badge/flask-%23000.svg?style=flat&logo=flask&logoColor=white)](https://palletsprojects.com/p/flask/)

A specialized compiler that translates SimuliX domain-specific language into optimized C++ code for numerical simulations and scientific computing.

## Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Installation](#installation)
- [Usage](#usage)
- [Language Reference](#language-reference)
- [API Endpoints](#api-endpoints)
- [Architecture](#architecture)
- [Contributing](#contributing)
- [License](#license)

## Overview

SimuliX Compiler is a source-to-source compiler that translates SimuliX code—a domain-specific language designed for mathematical modeling and simulation—into efficient C++ code. The compiler is particularly focused on processing differential equations and generating numerical solvers.

The project includes a complete parsing pipeline, code generation engine, and RESTful API service for integration with other tools.

## Features

- **Differential Equation Processing**: Specialized handling of differential equations with automatic coefficient extraction
- **Symbolic Mathematics**: Integration with SymPy for symbolic differentiation and manipulation
- **Dynamic Memory Management**: Automatic generation of C++ dynamic array allocation code
- **Macro System**: Support for parameterized macros with recursion protection
- **Model Definitions**: Object-oriented approach with model-to-class translation
- **Web API**: RESTful interface for integration with other tools and services
- **Cross-Platform**: Runs on Windows, macOS, and Linux

## Installation

### Prerequisites

- Python 3.8 or higher
- pip package manager

### Setup

1. Clone the repository:
   ```bash
   git clone https://github.com/your-username/SimulixCompiler.git
   cd SimulixCompiler
   ```

2. Create a virtual environment (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Create required directories:
   ```bash
   mkdir logs outputs
   ```

## Usage

### Running the Web Service

To start the SimuliX compiler service:

```bash
python main.py
```

The service will start on `http://localhost:5000` by default.

### Environment Variables

- `PORT`: Server port (default: 5000)
- `FLASK_DEBUG`: Enable debug mode (default: False)

### Example API Request

```bash
curl -X POST http://localhost:5000/run-code \
  -H "Content-Type: application/json" \
  -d '{
    "files": {
      "main.smlx": "var x: Real\nwrite(\"Hello SimuliX\")"
    }
  }'
```

## Language Reference

### Variable Declarations

```simulix
var variable_name: Type
var x: Real
var y, z: Integer
```

Supported types:
- `Integer` → `long int`
- `Real` → `long double`
- Custom C++ types

### Arrays and Vectors

```simulix
var vector_name[size]: Type
var matrix[rows][cols]: Real
```

### Control Structures

```simulix
// For loops
for i = 1 to 10 [, step]
for j = 1 to n, 2

// While loops
while condition
```

### Input/Output

```simulix
// Output
write(expression, expression, ...)
write("Value of x:", x)

// Input
read(variable, variable, ...)
read(x, y)
```

### Models

```simulix
def model ModelName(param1, param2, ...)
    var variables: Type
    equation diff(x) = expression
end model
```

### Macros

```simulix
macro macro_name(param1, param2, ...)
    // macro body
end macro
```

## API Endpoints

### `POST /run-code`

Compiles SimuliX code to C++.

**Request Body:**
```json
{
  "files": {
    "filename.smlx": "file content..."
  }
}
```

**Response:**
- `200`: Generated C++ code
- `400`: Invalid request data
- `500`: Compilation error

### `GET /health`

Health check endpoint.

**Response:**
```json
{"status": "healthy"}
```

### `GET /`

Main application endpoint.

## Architecture

The SimuliX Compiler follows a modular architecture:

```
┌─────────────────┐    ┌──────────────┐    ┌──────────────────┐
│   Web Service   │───▶│    Parser    │───▶│   Code Generator │
└─────────────────┘    └──────────────┘    └──────────────────┘
         │                     │                     │
         ▼                     ▼                     ▼
┌─────────────────┐    ┌──────────────┐    ┌──────────────────┐
│  File Handling  │    │   Globals    │    │   Math Engine    │
└─────────────────┘    └──────────────┘    └──────────────────┘
```

### Core Modules

1. **Parser** (`parser.py`): Handles lexical analysis and syntactic parsing of SimuliX code
2. **Generator** (`generator.py`): Processes differential equations and generates coefficient functions
3. **Utilities** (`utils.py`): Provides helper functions for file I/O and code formatting
4. **Globals** (`globals.py`): Maintains shared state across compilation phases
5. **Web Service** (`main.py`): Flask application providing RESTful API

### Data Flow

1. Source code is received via the web API
2. Parser processes the code and builds an abstract syntax tree
3. Generator extracts coefficients from differential equations
4. C++ code is generated and returned to the client

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a pull request

### Development Setup

```bash
# Install development dependencies
pip install -r requirements-dev.txt

# Run tests
python -m pytest tests/

# Check code style
flake8 .
```

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- [SymPy](https://www.sympy.org/) for symbolic mathematics capabilities
- [Flask](https://palletsprojects.com/p/flask/) for the web framework
- All contributors who have helped shape SimuliX Compiler
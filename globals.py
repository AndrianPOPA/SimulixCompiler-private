"""
Global state management module for the SimuliX compiler.

This module maintains shared state across the compiler pipeline, including:
- File handling state (open files, file contents)
- Macro definitions and processing state
- Variable declarations and equation data
- Code generation parameters

The global state approach simplifies data sharing between compilation phases
but requires careful management to avoid unintended side effects.
"""

# Dictionary mapping filenames to their contents for efficient file access
files = {}

# Set containing opened files to prevent circular inclusion loops
opened_files = set()

# Dictionary storing macro definitions: {name: (parameters, body_lines)}
macro_definitions = {}  

# Set tracking macros currently being processed to prevent infinite recursion
currently_processing = set()  

# List of declared vectors: [(name, [dimensions]), ...]
vectors = []

# Global indentation level for generated code formatting
spaces = 4

# Default output file path for generated code
file_name="/app/outputs/output.txt"

# Lists for equation processing and coefficient extraction
equations=[]
main_variables = []
all_variables = set()
equations_coefficients = []
final_coefficients = {}
other_diff_coeffs=[]
"""
Utility functions and helper classes for the SimuliX compiler.

This module provides essential utilities for:
- File I/O operations
- Output buffering
- Vector declaration processing
- Code generation helpers

The module centralizes common operations to reduce code duplication
and improve maintainability across the compiler pipeline.
"""

import globals

class OutputBuffer:
    """
    Simple buffer for capturing printed output.
    
    This class allows capturing output that would normally be printed
    to enable deferred processing or testing of generated content.
    """
    
    def __init__(self):
        """Initialize an empty output buffer."""
        self.content = ""
    
    def __str__(self):
        """Return the current buffer content as a string."""
        return self.content

# Global output buffer instance for capturing print operations
output_buffer = OutputBuffer()

class Utils:
    """
    Collection of static utility methods for the SimuliX compiler.
    
    This class provides file operations, output generation, and
    code formatting utilities used throughout the compilation process.
    """
    
    @staticmethod
    def write_in_file(*args, sep=" ", end="\n", file_name="/app/outputs/output.txt"):
        """
        Append formatted content to a file.
        
        Args:
            *args: Values to be written (converted to strings)
            sep (str): Separator between arguments (default: space)
            end (str): String appended after the last argument (default: newline)
            file_name (str): Path to the target file
            
        Note:
            Opens file in append mode, creating it if it doesn't exist.
        """
        with open(file_name, "a", encoding="utf-8") as f:
            f.write(sep.join(map(str, args)) + end)
    
    @staticmethod
    def read_file_model(file_name="/app/outputs/output.txt"):
        """
        Read all lines from a file.
        
        Args:
            file_name (str): Path to the file to read
            
        Returns:
            list: Lines from the file, or empty list if file doesn't exist
            
        Note:
            Returns an empty list rather than raising an exception
            if the file is not found, allowing graceful handling.
        """
        try:
            with open(file_name, "r", encoding="utf-8") as f:
                return f.readlines()
        except FileNotFoundError:
            return []
        
    @staticmethod
    def insert_before_of(before_of, *args, sep=" ", end="\n", file_name="/app/outputs/output.txt"):
        """
        Insert content before a specific line in a file.
        
        This method reads the entire file, then rewrites it with new content
        inserted before the first occurrence of the specified line.
        
        Args:
            before_of (str): Line content to search for
            *args: Content to insert before the matched line
            sep (str): Separator between arguments
            end (str): String appended after the last argument
            file_name (str): Path to the target file
            
        Note:
            If the target line isn't found, a warning is appended to the file.
            This operation has O(n) complexity where n is file size.
        """
        linii = Utils.read_file_model(file_name)
        text_formatat = sep.join(map(str, args)) + (end if end != "" else "")  # Creează textul de adăugat
        gasit = False

        with open(file_name, "w", encoding="utf-8") as f:
            for linie in linii:
                if linie.strip() == before_of.strip():
                    f.write(text_formatat)  # Scriem textul înainte de linia găsită
                    gasit = True
                f.write(linie)  # Scriem linia curentă

        if not gasit:
            Utils.write_in_file(f"Atenție: '{before_of}' nu a fost găsit în {file_name}!")

    @staticmethod
    def reset_file(file_name="/app/outputs/output.txt"):
        """
        Truncate a file to zero length.
        
        Args:
            file_name (str): Path to the file to reset
            
        Note:
            Opens the file in write mode, which truncates it to empty.
        """
        with open(file_name, "w", encoding="utf-8") as f:
            pass  # Deschide fișierul în mod write și îl golește

    @staticmethod
    def capture_print(*args, sep=' ', end='\n'):
        """
        Capture print output in a buffer instead of writing to stdout.
        
        This method allows collecting generated output for later processing
        rather than immediately writing it to a file or stdout.
        
        Args:
            *args: Values to be captured (converted to strings)
            sep (str): Separator between arguments
            end (str): String appended after the last argument
            
        Returns:
            OutputBuffer: The global output buffer instance
        """
        # Convertim argumentele la string-uri și le unim cu sep
        output_string = sep.join(str(arg) for arg in args)
        
        # Adăugăm la rezultatul existent
        output_buffer.content += output_string + end
        
        # Returnăm obiectul buffer (același de fiecare dată)
        return output_buffer
    
    @staticmethod
    def clear_captured_output():
        """
        Clear the captured output buffer.
        
        Returns:
            OutputBuffer: The cleared global output buffer instance
        """
        output_buffer.content = ""
        return output_buffer
    
    @staticmethod
    def process_print_vector():
        """
        Generate C++ code for dynamic vector declarations.
        
        Processes the global vectors list to generate appropriate
        C++ dynamic memory allocation code for multi-dimensional arrays.
        
        Note:
            Uses the global [vectors](file:///c%3A/Users/Andrian/Documents/GitHub/SimulixCompiler-private/globals.py#L17-L17) list and writes directly to output file.
        """
        for vector in globals.vectors:
            number_of_indices=len(vector[1])
            Utils.write_in_file(" " * globals.spaces,"long int","*" * number_of_indices," ",vector[0]," = new long int","*" * (number_of_indices-1),
                "[",vector[1][0],"];",sep="")
            if number_of_indices>1:
                Utils.process_new_int_vector(vector[0],vector[1],1,number_of_indices)

    @staticmethod
    def process_print_vector_model():
        """
        Generate C++ code for dynamic vector declarations in model context.
        
        Similar to [process_print_vector](file:///c%3A/Users/Andrian/Documents/GitHub/SimulixCompiler-private/utils.py#L75-L83) but captures output in buffer instead of writing to file.
        
        Note:
            Uses the global [vectors](file:///c%3A/Users/Andrian/Documents/GitHub/SimulixCompiler-private/globals.py#L17-L17) list and captures output in buffer.
        """
        for vector in globals.vectors:
            number_of_indices=len(vector[1])
            Utils.capture_print(" " * globals.spaces,"long int","*" * number_of_indices," ",vector[0]," = new long int","*" * (number_of_indices-1),
                "[",vector[1][0],"];",sep="")
            if number_of_indices>1:
                Utils.process_new_int_vector_model(vector[0],vector[1],1,number_of_indices)

    @staticmethod
    def process_new_int_vector(name,indices,iteration,number_of_indices):
        """
        Recursively generate nested loop structures for multi-dimensional vector allocation.
        
        This method creates the nested for-loops needed to allocate memory
        for each dimension of a multi-dimensional dynamic array.
        
        Args:
            name (str): Vector identifier
            indices (list): Dimension sizes
            iteration (int): Current nesting level
            number_of_indices (int): Total number of dimensions
            
        Note:
            Directly modifies global indentation level [spaces](file:///c%3A/Users/Andrian/Documents/GitHub/SimulixCompiler-private/globals.py#L19-L19).
        """
        Utils.write_in_file(" " * globals.spaces,"for ( int ","i"+str(iteration)," = 0; ","i"+str(iteration)," < ",indices[iteration-1],"; ++",
            "i"+str(iteration),")",sep="")
        Utils.write_in_file(" " * globals.spaces, "{",sep="")
        globals.spaces+=4
        Utils.write_in_file(" " * globals.spaces,name, ''.join(f'[{f"i{i+1}"}]' for i in range(iteration))," = new long int",
            "*" * (number_of_indices-iteration-1),"[",indices[iteration],"];",sep="")
        if number_of_indices-1!=iteration:
            Utils.process_new_int_vector(name,indices,iteration+1,number_of_indices)
        globals.spaces-=4
        Utils.write_in_file(" " * globals.spaces,"}",sep="")

    @staticmethod
    def process_new_int_vector_model(name,indices,iteration,number_of_indices):
        """
        Recursively generate nested loop structures for model context vector allocation.
        
        Similar to [process_new_int_vector](file:///c%3A/Users/Andrian/Documents/GitHub/SimulixCompiler-private/utils.py#L90-L101) but captures output in buffer instead of writing to file.
        
        Args:
            name (str): Vector identifier
            indices (list): Dimension sizes
            iteration (int): Current nesting level
            number_of_indices (int): Total number of dimensions
            
        Note:
            Directly modifies global indentation level [spaces](file:///c%3A/Users/Andrian/Documents/GitHub/SimulixCompiler-private/globals.py#L19-L19).
        """
        Utils.capture_print(" " * globals.spaces,"for ( int ","i"+str(iteration)," = 0; ","i"+str(iteration)," < ",indices[iteration-1],"; ++",
            "i"+str(iteration),")",sep="")
        Utils.capture_print(" " * globals.spaces, "{",sep="")
        globals.spaces+=4
        Utils.capture_print(" " * globals.spaces,name, ''.join(f'[{f"i{i+1}"}]' for i in range(iteration))," = new long int",
            "*" * (number_of_indices-iteration-1),"[",indices[iteration],"];",sep="")
        if number_of_indices-1!=iteration:
            Utils.process_new_int_vector_model(name,indices,iteration+1,number_of_indices)
        globals.spaces-=4
        Utils.capture_print(" " * globals.spaces,"}",sep="")
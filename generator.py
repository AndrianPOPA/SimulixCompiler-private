import globals
import re
from utils import Utils
from sympy import symbols, diff
from sympy.parsing.sympy_parser import parse_expr

class Generator:
    @staticmethod
    def floatA():
        """
        Generates the function A(variables, i) that returns coefficients of 't'
        Uses a switch statement to return different coefficient products based on case i
        """
        Utils.write_in_file("//Coefficients of t")
        Utils.write_in_file("float A(",end="")
        # Write all main variables as function parameters
        for iteration in globals.main_variables:
            Utils.write_in_file(iteration,",",sep="",end="")
        Utils.write_in_file("i)")
        globals.spaces+=8
        Utils.write_in_file(' ' * (globals.spaces-8),"{\n",' ' * (globals.spaces-4),"switch(i)\n",' ' * (globals.spaces-4),"{",sep="")

        # Generate case statements for each coefficient
        for iteration in range(len(globals.final_coefficients["t"])):
            # Multiply all coefficients together and return the result
            Utils.write_in_file(" " * globals.spaces, "case ", iteration + 1, ": return ", "*".join(map(str, globals.final_coefficients["t"][iteration])), end=";\n", sep="")
        globals.spaces-=8
        Utils.write_in_file(" "*(globals.spaces+4),"}\n"," "*globals.spaces,"}",sep="")
    
    @staticmethod
    def floatgradA():
        """
        Generates the gradient function gradA(variables, i, j)
        Computes first derivatives of coefficients with respect to each variable
        Uses nested switch statements for coefficient index (i) and variable index (j)
        """
        Utils.write_in_file("float gradA(",end="")
        # Write all main variables as function parameters
        for iteration in globals.main_variables:
            Utils.write_in_file(iteration,",",sep="",end="")
        Utils.write_in_file("i,j)")
        globals.spaces+=8
        Utils.write_in_file(' ' * (globals.spaces-8),"{\n",' ' * (globals.spaces-4),"switch(i)\n",' ' * (globals.spaces-4),"{",sep="")

        # Outer switch: iterate through each coefficient
        for iteration in range(len(globals.final_coefficients["t"])):
            S = symbols('S')
            # Parse the coefficient expression using sympy
            f = parse_expr("*".join(map(str, globals.final_coefficients["t"][iteration])), local_dict={'S': S})
            Utils.write_in_file(" "*globals.spaces,"case ",iteration+1,":",sep="")
            globals.spaces+=4
            Utils.write_in_file(' ' * globals.spaces,"switch(j)\n",' ' * globals.spaces,"{",sep="")
            # Inner switch: iterate through variables to compute derivatives
            for iteration_2 in range(len(globals.main_variables)):
                deriv=parse_expr(globals.main_variables[iteration_2], local_dict={'S':S})
                Utils.write_in_file(' ' * (globals.spaces+4), "//Coefficient: ",f,sep="")
                Utils.write_in_file(' ' * (globals.spaces+4), "//Derivative with respect to: ",deriv,sep="")
                # Compute and write the derivative
                Utils.write_in_file(" "*(globals.spaces+4),"case ",iteration_2+1,": return ",diff(f,deriv),end=";\n",sep="")
                Utils.write_in_file()
            Utils.write_in_file(' '*globals.spaces,"}",sep="")
            globals.spaces-=4
        globals.spaces-=8
        Utils.write_in_file(" "*(globals.spaces+4),"}\n"," "*globals.spaces,"}",sep="")

    @staticmethod
    def hessgradA():
        """
        Generates the Hessian function hessA(variables, i, j, k)
        Computes second derivatives (Hessian matrix elements) of coefficients
        Uses triple-nested switch statements for coefficient (i), first variable (j), and second variable (k)
        """
        Utils.write_in_file("float hessA(",end="")
        # Write all main variables as function parameters
        for iteration in globals.main_variables:
            Utils.write_in_file(iteration,",",sep="",end="")
        Utils.write_in_file("i,j,k)")
        globals.spaces+=8
        Utils.write_in_file(' ' * (globals.spaces-8),"{\n",' ' * (globals.spaces-4),"switch(i)\n",' ' * (globals.spaces-4),"{",sep="")

        # Outer switch: iterate through each coefficient
        for iteration in range(len(globals.final_coefficients["t"])):
            S = symbols('S')
            # Parse the coefficient expression
            f = parse_expr("*".join(map(str, globals.final_coefficients["t"][iteration])), local_dict={'S': S})
            Utils.write_in_file(" "*globals.spaces,"case ",iteration+1,":",sep="")
            globals.spaces+=4
            Utils.write_in_file(' ' * globals.spaces,"switch(j)\n",' ' * globals.spaces,"{",sep="")
            # Middle switch: first derivative variable
            for iteration_2 in range(len(globals.main_variables)):
                deriv=parse_expr(globals.main_variables[iteration_2], local_dict={'S':S})
                # Compute first derivative
                first_diff=diff(f,deriv)
                Utils.write_in_file(" "*(globals.spaces+4),"case ",iteration_2+1,":",sep="")
                globals.spaces+=4
                Utils.write_in_file(' ' * (globals.spaces+4),"switch(k)\n",' ' * (globals.spaces+4),"{",sep="")
                globals.spaces+=4
                # Inner switch: second derivative variable
                for iteration_3 in range(len(globals.main_variables)):
                    deriv_2=parse_expr(globals.main_variables[iteration_3], local_dict={'S':S})
                    Utils.write_in_file(' ' * (globals.spaces+4), "//Coefficient: ",f,sep="")
                    Utils.write_in_file(' ' * (globals.spaces+4), "//First derivative with respect to: ",deriv,sep="")
                    Utils.write_in_file(' ' * (globals.spaces+4), "//First derivative: ",first_diff,sep="")
                    Utils.write_in_file(' ' * (globals.spaces+4), "//Second derivative with respect to: ",deriv_2,sep="")
                    # Compute and write the second derivative
                    Utils.write_in_file(" "*(globals.spaces+4),"case ",iteration_3+1,": return ",diff(first_diff,deriv_2),end=";\n",sep="")
                    Utils.write_in_file()
                Utils.write_in_file(' '*globals.spaces,"}",sep="")
                globals.spaces-=8
            Utils.write_in_file(' '*globals.spaces,"}",sep="")
            globals.spaces-=4
        globals.spaces-=8
        Utils.write_in_file(" "*(globals.spaces+4),"}\n"," "*globals.spaces,"}",sep="")

    @staticmethod
    def floatB():
        """
        Generates the function B(variables, i, j) for remaining coefficients
        Returns coefficients for differential equations (excluding 't' coefficients)
        Uses nested switch statements for equation index (i) and coefficient index (j)
        """
        Utils.write_in_file("// Rest of the coefficients: ")
        Utils.write_in_file("float B(",end="")
        # Write all main variables as function parameters
        for iteration in globals.main_variables:
            Utils.write_in_file(iteration,",",sep="",end="")
        Utils.write_in_file("i,j)")
        globals.spaces+=8
        Utils.write_in_file(' ' * (globals.spaces-8),"{\n",' ' * (globals.spaces-4),"switch(i)\n",' ' * (globals.spaces-4),"{",sep="")
        # Outer switch: iterate through main variables (equations)
        for iteration in range(len(globals.main_variables)):
            Utils.write_in_file(" "*(globals.spaces),"case ",iteration+1,":",sep="")
            Utils.write_in_file(' ' * (globals.spaces+4),"switch(j)\n",' ' * (globals.spaces+4),"{",sep="")
            # Inner switch: iterate through other differential coefficients
            for iteration_2 in range(len(globals.other_diff_coeffs)):
                # Multiply coefficients and return
                Utils.write_in_file(" "*(globals.spaces+8),"case ",iteration_2+1,": return ","*".join(map(str, globals.other_diff_coeffs[iteration_2][iteration])),end=";\n",sep="")
            Utils.write_in_file(" "*(globals.spaces+4),"}",sep="")
        globals.spaces-=8
        Utils.write_in_file(" "*(globals.spaces+4),"}\n"," "*globals.spaces,"}",sep="")
        
    @staticmethod
    def floatgradB():
        """
        Generates the gradient function gradB(variables, i, j, derivi)
        Computes first derivatives of B coefficients with respect to each variable
        Uses triple-nested switch statements for equation (i), coefficient (j), and derivative variable (derivi)
        """
        Utils.write_in_file("float gradB(",end="")
        # Write all main variables as function parameters
        for iteration in globals.main_variables:
            Utils.write_in_file(iteration,",",sep="",end="")
        Utils.write_in_file("i,j,derivi)")
        globals.spaces+=8
        Utils.write_in_file(' ' * (globals.spaces-8),"{\n",' ' * (globals.spaces-4),"switch(i)\n",' ' * (globals.spaces-4),"{",sep="")
        # Outer switch: iterate through main variables (equations)
        for iteration in range(len(globals.main_variables)):
            W1,S = symbols('W1 S')

            Utils.write_in_file(" "*(globals.spaces),"case ",iteration+1,":",sep="")
            Utils.write_in_file(' ' * (globals.spaces+4),"switch(j)\n",' ' * (globals.spaces+4),"{",sep="")
            # Middle switch: iterate through other differential coefficients
            for iteration_2 in range(len(globals.other_diff_coeffs)):
                # Parse the coefficient expression
                f = parse_expr("*".join(map(str, globals.other_diff_coeffs[iteration_2][iteration])), local_dict={'S': S})
                Utils.write_in_file(" "*(globals.spaces+8),"case ",iteration_2+1,":",sep="")
                Utils.write_in_file(' ' * (globals.spaces+12),"switch(k)\n",' ' * (globals.spaces+12),"{",sep="")
                # Inner switch: iterate through variables for derivatives
                for iteration_3 in range(len(globals.main_variables)):
                    deriv=parse_expr(globals.main_variables[iteration_3], local_dict={'S':S})
                    Utils.write_in_file(' ' * (globals.spaces+16), "//Coefficient: ",f,sep="")
                    Utils.write_in_file(' ' * (globals.spaces+16), "//Derivative with respect to: ",deriv,sep="")
                    # Compute and write the derivative
                    Utils.write_in_file(" "*(globals.spaces+16),"case ",iteration_3+1,": return ",diff(f,deriv),end=";\n",sep="")
                    Utils.write_in_file()
                Utils.write_in_file(" "*(globals.spaces+12),"}",sep="")
            Utils.write_in_file(" "*(globals.spaces+4),"}",sep="")
        globals.spaces-=8
        Utils.write_in_file(" "*(globals.spaces+4),"}\n"," "*globals.spaces,"}",sep="")
    
    @staticmethod
    def floathessB():
        """
        Generates the Hessian function hessB(variables, i, j, k, l)
        Computes second derivatives of B coefficients (Hessian matrix elements)
        Uses quadruple-nested switch statements for equation (i), coefficient (j), 
        first variable (k), and second variable (l)
        """
        Utils.write_in_file("float hessB(",end="")
        # Write all main variables as function parameters
        for iteration in globals.main_variables:
            Utils.write_in_file(iteration,",",sep="",end="")
        Utils.write_in_file("i,j,k,l)")
        globals.spaces+=8
        Utils.write_in_file(' ' * (globals.spaces-8),"{\n",' ' * (globals.spaces-4),"switch(i)\n",' ' * (globals.spaces-4),"{",sep="")
        # Outermost switch: iterate through main variables (equations)
        for iteration in range(len(globals.main_variables)):
            W1,S = symbols('W1 S')

            Utils.write_in_file(" "*(globals.spaces),"case ",iteration+1,":",sep="")
            Utils.write_in_file(' ' * (globals.spaces+4),"switch(j)\n",' ' * (globals.spaces+4),"{",sep="")
            # Second level switch: iterate through other differential coefficients
            for iteration_2 in range(len(globals.other_diff_coeffs)):
                # Parse the coefficient expression
                f = parse_expr("*".join(map(str, globals.other_diff_coeffs[iteration_2][iteration])), local_dict={'S': S})
                Utils.write_in_file(" "*(globals.spaces+8),"case ",iteration_2+1,":",sep="")
                Utils.write_in_file(' ' * (globals.spaces+12),"switch(k)\n",' ' * (globals.spaces+12),"{",sep="")
                # Third level switch: first derivative variable
                for iteration_3 in range(len(globals.main_variables)):
                    deriv=parse_expr(globals.main_variables[iteration_3], local_dict={'S':S})
                    # Compute first derivative
                    first_diff=diff(f,deriv)
                    Utils.write_in_file(" "*(globals.spaces+16),"case ",iteration_3+1,end=";\n",sep="")
                    Utils.write_in_file(' ' * (globals.spaces+20),"switch(l)\n",' ' * (globals.spaces+20),"{",sep="")
                    globals.spaces+=4
                    # Innermost switch: second derivative variable
                    for iteration_4 in range(len(globals.main_variables)):
                        deriv_2=parse_expr(globals.main_variables[iteration_4], local_dict={'S':S})
                        Utils.write_in_file(" "*(globals.spaces+20),"//Coefficient: ",f,sep="")
                        Utils.write_in_file(" "*(globals.spaces+20),"//Derivative with respect to: ",deriv,sep="")
                        Utils.write_in_file(" "*(globals.spaces+20),"//First derivative: ",first_diff,sep="")
                        Utils.write_in_file(" "*(globals.spaces+20),"//Derivative with respect to: ",deriv_2,sep="")
                        # Compute and write the second derivative
                        Utils.write_in_file(" "*(globals.spaces+20),"case ",iteration_4+1,": return ",diff(first_diff,deriv_2),end=";\n",sep="")
                        Utils.write_in_file()
                    Utils.write_in_file(" "*(globals.spaces+16),"}",sep="")
                    globals.spaces-=4
                Utils.write_in_file(" "*(globals.spaces+12),"}",sep="")
            Utils.write_in_file(" "*(globals.spaces+4),"}",sep="")
        globals.spaces-=8
        Utils.write_in_file(" "*(globals.spaces+4),"}\n"," "*globals.spaces,"}",sep="")

    
    def process_equation_coefficients():
        """
        Main processing function that extracts and organizes coefficients from differential equations
        
        Process:
        1. First pass: Collect all variables from the equations
        2. Second pass: Extract coefficients for each variable in each equation
        3. Reorganize coefficients by variable
        4. Separate coefficients for variables other than 't'
        """
        # First pass: collect all variables from diff() expressions
        for equation in globals.equations:
            # Find the left side variable (e.g., diff(x) = ...)
            first_diff = re.search(r"diff\((.*?)\)\s*=", equation)
            if first_diff:
                globals.main_variables.append(first_diff.group(1))
            
            # Extract the right side of the equation
            right_side = equation.split('=')[1]
            # Find all variables inside diff() on the right side
            vars_in_diffs = re.findall(r'diff\(([a-zA-Z0-9]+)\)', right_side)
            globals.all_variables.update(vars_in_diffs)
        
        # Sort variables for consistent ordering
        all_variables_list = sorted(list(globals.all_variables))
        
        # Second pass: process coefficients for each equation
        for equation in globals.equations:
            # Get the right side of the equation
            right_side = equation.split('=')[1].strip()
            # Split into terms (assuming addition)
            terms = right_side.split('+')
            
            # Initialize coefficients dictionary with '0' for all variables
            current_coefficients = {var: ['0'] for var in all_variables_list}
            
            # Process each term to extract coefficients
            for term in terms:
                # Find the variable in diff(variable)
                diff_match = re.search(r'diff\(([a-zA-Z0-9]+)\)', term)
                if diff_match:
                    var = diff_match.group(1)
                    # Extract coefficient (everything before diff())
                    coef = term[:diff_match.start()].strip()
                    
                    # Clean up the coefficient string
                    if coef:
                        # Remove leading '+' sign
                        if coef.startswith('+'):
                            coef = coef[1:]
                        coef = coef.strip()
                        # Remove trailing '*' multiplication sign
                        if coef.endswith('*'):
                            coef = coef[:-1]
                        # Default to '1' if coefficient is empty
                        if not coef:
                            coef = '1'
                    else:
                        coef = '1'
                    
                    # Store the coefficient for this variable
                    current_coefficients[var] = [coef]
            
            # Add to global list of equation coefficients
            globals.equations_coefficients.append(current_coefficients)
        
        # Reorganize coefficients: group by variable across all equations
        for var in all_variables_list:
            globals.final_coefficients[var] = []
            for eq_coef in globals.equations_coefficients:
                globals.final_coefficients[var].append(eq_coef[var])
        
        # Separate coefficients for variables other than 't'
        # (t coefficients are handled separately in floatA)
        for key in globals.final_coefficients:
            if key == "t":
                continue
            globals.other_diff_coeffs.append(globals.final_coefficients[key])
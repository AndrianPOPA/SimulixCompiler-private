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
        for var in globals.main_variables:
            Utils.write_in_file(var,",",sep="",end="")
        Utils.write_in_file("int i)")
        globals.spaces+=8
        Utils.write_in_file(' ' * (globals.spaces-8),"{\n",' ' * (globals.spaces-4),"switch(i)\n",' ' * (globals.spaces-4),"{",sep="")

        # Generate case statements for each coefficient
        for idx in range(len(globals.final_coefficients["t"])):
            Utils.write_in_file(" " * globals.spaces, "case ", idx + 1, ": return ",
                              globals.final_coefficients["t"][idx], end=";\n", sep="")
        globals.spaces-=8
        Utils.write_in_file(" "*(globals.spaces+4),"}\n"," "*globals.spaces,"}",sep="")

    @staticmethod
    def floatgradA():
        """
        Generates the gradient function gradA(variables, i, j)
        Computes first derivatives of coefficients with respect to each variable
        Uses nested switch statements for coefficient index (i) and variable index (j)
        """
        Utils.write_in_file("float gradA(", end="")

        # Write all main variables as function parameters
        for var in globals.main_variables:
            Utils.write_in_file(var, ",", sep="", end="")
        Utils.write_in_file("int i, int j)")

        globals.spaces += 8
        Utils.write_in_file(' ' * (globals.spaces - 8), "{\n", ' ' * (globals.spaces - 4),
                            "switch(i)\n", ' ' * (globals.spaces - 4), "{", sep="")

        # Create a local dict with all main variables as symbols
        local_dict = {var: symbols(var) for var in globals.main_variables}

        # Outer switch: iterate through each coefficient
        for coef_idx in range(len(globals.final_coefficients["t"])):
            coef_str = globals.final_coefficients["t"][coef_idx]

            # Parse the coefficient expression using sympy
            try:
                f = parse_expr(coef_str, local_dict=local_dict)
            except Exception as e:
                print(f"Error parsing coefficient: {coef_str}, {e}")
                f = None

            Utils.write_in_file(" " * globals.spaces, "case ", coef_idx + 1, ":", sep="")
            globals.spaces += 4
            Utils.write_in_file(' ' * globals.spaces, "switch(j)\n", ' ' * globals.spaces, "{", sep="")

            # Inner switch: iterate through variables to compute derivatives
            for var_idx, var_name in enumerate(globals.main_variables):
                var_symbol = local_dict[var_name]

                Utils.write_in_file(' ' * (globals.spaces + 4), "// Coefficient: ", coef_str, sep="")
                Utils.write_in_file(' ' * (globals.spaces + 4), "// Derivative w.r.t. ", var_name, sep="")

                # Compute the derivative
                if f is not None:
                    derivative = diff(f, var_symbol)
                else:
                    derivative = 0

                Utils.write_in_file(" " * (globals.spaces + 4), "case ", var_idx + 1,
                                  ": return ", derivative, end=";\n", sep="")
                Utils.write_in_file()

            Utils.write_in_file(' ' * globals.spaces, "}", sep="")
            globals.spaces -= 4

        globals.spaces -= 8
        Utils.write_in_file(" " * (globals.spaces + 4), "}\n", " " * globals.spaces, "}", sep="")

    @staticmethod
    def floathessA():
        """
        Generates the Hessian function hessA(variables, i, j, k)
        Computes second derivatives (Hessian matrix elements) of coefficients
        Uses triple-nested switch statements for coefficient (i), first variable (j), and second variable (k)
        """
        Utils.write_in_file("float hessA(",end="")
        # Write all main variables as function parameters
        for var in globals.main_variables:
            Utils.write_in_file(var,",",sep="",end="")
        Utils.write_in_file("int i, int j, int k)")
        globals.spaces+=8
        Utils.write_in_file(' ' * (globals.spaces-8),"{\n",' ' * (globals.spaces-4),"switch(i)\n",' ' * (globals.spaces-4),"{",sep="")

        # Create local dict with symbols
        local_dict = {var: symbols(var) for var in globals.main_variables}

        # Outer switch: iterate through each coefficient
        for coef_idx in range(len(globals.final_coefficients["t"])):
            coef_str = globals.final_coefficients["t"][coef_idx]

            # Parse the coefficient expression
            try:
                f = parse_expr(coef_str, local_dict=local_dict)
            except Exception as e:
                print(f"Error parsing coefficient: {coef_str}, {e}")
                f = None

            Utils.write_in_file(" "*globals.spaces,"case ",coef_idx+1,":",sep="")
            globals.spaces+=4
            Utils.write_in_file(' ' * globals.spaces,"switch(j)\n",' ' * globals.spaces,"{",sep="")

            # Middle switch: first derivative variable
            for var1_idx, var1_name in enumerate(globals.main_variables):
                var1_symbol = local_dict[var1_name]

                # Compute first derivative
                first_diff = diff(f, var1_symbol) if f is not None else 0

                Utils.write_in_file(" "*(globals.spaces+4),"case ",var1_idx+1,":",sep="")
                globals.spaces+=4
                Utils.write_in_file(' ' * (globals.spaces+4),"switch(k)\n",' ' * (globals.spaces+4),"{",sep="")
                globals.spaces+=4

                # Inner switch: second derivative variable
                for var2_idx, var2_name in enumerate(globals.main_variables):
                    var2_symbol = local_dict[var2_name]

                    Utils.write_in_file(' ' * (globals.spaces+4), "// Coefficient: ", coef_str, sep="")
                    Utils.write_in_file(' ' * (globals.spaces+4), "// d/d", var1_name, sep="")
                    Utils.write_in_file(' ' * (globals.spaces+4), "// d²/d", var2_name, sep="")

                    # Compute and write the second derivative
                    second_diff = diff(first_diff, var2_symbol) if first_diff != 0 else 0
                    Utils.write_in_file(" "*(globals.spaces+4),"case ",var2_idx+1,": return ",second_diff,end=";\n",sep="")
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
        Utils.write_in_file("// Rest of the coefficients")
        Utils.write_in_file("float B(",end="")
        # Write all main variables as function parameters
        for var in globals.main_variables:
            Utils.write_in_file(var,",",sep="",end="")
        Utils.write_in_file("int i, int j)")
        globals.spaces+=8
        Utils.write_in_file(' ' * (globals.spaces-8),"{\n",' ' * (globals.spaces-4),"switch(i)\n",' ' * (globals.spaces-4),"{",sep="")

        # Outer switch: iterate through main variables (equations)
        for eq_idx in range(len(globals.main_variables)):
            Utils.write_in_file(" "*(globals.spaces),"case ",eq_idx+1,":",sep="")
            Utils.write_in_file(' ' * (globals.spaces+4),"switch(j)\n",' ' * (globals.spaces+4),"{",sep="")

            # Inner switch: iterate through other differential coefficients
            for coef_idx in range(len(globals.other_diff_coeffs)):
                coef_str = globals.other_diff_coeffs[coef_idx][eq_idx]
                Utils.write_in_file(" "*(globals.spaces+8),"case ",coef_idx+1,": return ",coef_str,end=";\n",sep="")

            Utils.write_in_file(" "*(globals.spaces+4),"}",sep="")

        globals.spaces-=8
        Utils.write_in_file(" "*(globals.spaces+4),"}\n"," "*globals.spaces,"}",sep="")

    @staticmethod
    def floatgradB():
        """
        Generates the gradient function gradB(variables, i, j, k)
        Computes first derivatives of B coefficients with respect to each variable
        Uses triple-nested switch statements for equation (i), coefficient (j), and derivative variable (k)
        """
        Utils.write_in_file("float gradB(",end="")
        # Write all main variables as function parameters
        for var in globals.main_variables:
            Utils.write_in_file(var,",",sep="",end="")
        Utils.write_in_file("int i, int j, int k)")
        globals.spaces+=8
        Utils.write_in_file(' ' * (globals.spaces-8),"{\n",' ' * (globals.spaces-4),"switch(i)\n",' ' * (globals.spaces-4),"{",sep="")

        # Create local dict with symbols
        local_dict = {var: symbols(var) for var in globals.main_variables}

        # Outer switch: iterate through main variables (equations)
        for eq_idx in range(len(globals.main_variables)):
            Utils.write_in_file(" "*(globals.spaces),"case ",eq_idx+1,":",sep="")
            Utils.write_in_file(' ' * (globals.spaces+4),"switch(j)\n",' ' * (globals.spaces+4),"{",sep="")

            # Middle switch: iterate through other differential coefficients
            for coef_idx in range(len(globals.other_diff_coeffs)):
                coef_str = globals.other_diff_coeffs[coef_idx][eq_idx]

                # Parse the coefficient expression
                try:
                    f = parse_expr(coef_str, local_dict=local_dict)
                except Exception as e:
                    print(f"Error parsing coefficient: {coef_str}, {e}")
                    f = None

                Utils.write_in_file(" "*(globals.spaces+8),"case ",coef_idx+1,":",sep="")
                Utils.write_in_file(' ' * (globals.spaces+12),"switch(k)\n",' ' * (globals.spaces+12),"{",sep="")

                # Inner switch: iterate through variables for derivatives
                for var_idx, var_name in enumerate(globals.main_variables):
                    var_symbol = local_dict[var_name]

                    Utils.write_in_file(' ' * (globals.spaces+16), "// Coefficient: ", coef_str, sep="")
                    Utils.write_in_file(' ' * (globals.spaces+16), "// d/d", var_name, sep="")

                    # Compute and write the derivative
                    derivative = diff(f, var_symbol) if f is not None else 0
                    Utils.write_in_file(" "*(globals.spaces+16),"case ",var_idx+1,": return ",derivative,end=";\n",sep="")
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
        for var in globals.main_variables:
            Utils.write_in_file(var,",",sep="",end="")
        Utils.write_in_file("int i, int j, int k, int l)")
        globals.spaces+=8
        Utils.write_in_file(' ' * (globals.spaces-8),"{\n",' ' * (globals.spaces-4),"switch(i)\n",' ' * (globals.spaces-4),"{",sep="")

        # Create local dict with symbols
        local_dict = {var: symbols(var) for var in globals.main_variables}

        # Outermost switch: iterate through main variables (equations)
        for eq_idx in range(len(globals.main_variables)):
            Utils.write_in_file(" "*(globals.spaces),"case ",eq_idx+1,":",sep="")
            Utils.write_in_file(' ' * (globals.spaces+4),"switch(j)\n",' ' * (globals.spaces+4),"{",sep="")

            # Second level switch: iterate through other differential coefficients
            for coef_idx in range(len(globals.other_diff_coeffs)):
                coef_str = globals.other_diff_coeffs[coef_idx][eq_idx]

                # Parse the coefficient expression
                try:
                    f = parse_expr(coef_str, local_dict=local_dict)
                except Exception as e:
                    print(f"Error parsing coefficient: {coef_str}, {e}")
                    f = None

                Utils.write_in_file(" "*(globals.spaces+8),"case ",coef_idx+1,":",sep="")
                Utils.write_in_file(' ' * (globals.spaces+12),"switch(k)\n",' ' * (globals.spaces+12),"{",sep="")

                # Third level switch: first derivative variable
                for var1_idx, var1_name in enumerate(globals.main_variables):
                    var1_symbol = local_dict[var1_name]

                    # Compute first derivative
                    first_diff = diff(f, var1_symbol) if f is not None else 0

                    Utils.write_in_file(" "*(globals.spaces+16),"case ",var1_idx+1,":",sep="")
                    Utils.write_in_file(' ' * (globals.spaces+20),"switch(l)\n",' ' * (globals.spaces+20),"{",sep="")
                    globals.spaces+=4

                    # Innermost switch: second derivative variable
                    for var2_idx, var2_name in enumerate(globals.main_variables):
                        var2_symbol = local_dict[var2_name]

                        Utils.write_in_file(" "*(globals.spaces+20),"// Coefficient: ",coef_str,sep="")
                        Utils.write_in_file(" "*(globals.spaces+20),"// d/d",var1_name,sep="")
                        Utils.write_in_file(" "*(globals.spaces+20),"// d²/d",var2_name,sep="")

                        # Compute and write the second derivative
                        second_diff = diff(first_diff, var2_symbol) if first_diff != 0 else 0
                        Utils.write_in_file(" "*(globals.spaces+20),"case ",var2_idx+1,": return ",second_diff,end=";\n",sep="")
                        Utils.write_in_file()

                    Utils.write_in_file(" "*(globals.spaces+16),"}",sep="")
                    globals.spaces-=4

                Utils.write_in_file(" "*(globals.spaces+12),"}",sep="")

            Utils.write_in_file(" "*(globals.spaces+4),"}",sep="")

        globals.spaces-=8
        Utils.write_in_file(" "*(globals.spaces+4),"}\n"," "*globals.spaces,"}",sep="")

    @staticmethod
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
            # Extract the left side (what's being differentiated)
            left_match = re.search(r"diff\(([a-zA-Z0-9_]+)\)\s*=", equation)
            if left_match:
                main_var = left_match.group(1)
                globals.main_variables.append(main_var)

            # Extract the right side
            right_side = equation.split('=')[1].strip()

            # Find all diff() types on right side (t, W1, W2, w3, w4, etc.)
            diff_types = re.findall(r'diff\(([a-zA-Z0-9_]+)\)', right_side)
            globals.all_variables.update(diff_types)

        all_variables_list = sorted(list(globals.all_variables))

        # Second pass: extract coefficients for each differential type
        for equation in globals.equations:
            right_side = equation.split('=')[1].strip()

            # Initialize all coefficients to 0
            current_coefficients = {var: '0' for var in all_variables_list}

            # Split by + but handle - signs properly
            right_side_normalized = right_side.replace(' - ', ' + -')
            terms = [t.strip() for t in right_side_normalized.split('+') if t.strip()]

            for term in terms:
                term = term.strip()

                # Find which differential this term contributes to
                diff_match = re.search(r'\*\s*diff\(([a-zA-Z0-9_]+)\)', term)
                if diff_match:
                    diff_var = diff_match.group(1)

                    # Extract everything before diff() as the coefficient
                    coef = term[:diff_match.start()].strip()

                    # Clean up the coefficient
                    if coef.endswith('*'):
                        coef = coef[:-1].strip()

                    if not coef or coef == '+':
                        coef = '1'
                    elif coef == '-':
                        coef = '-1'

                    current_coefficients[diff_var] = coef

            globals.equations_coefficients.append(current_coefficients)

        # Reorganize coefficients by variable
        for var in all_variables_list:
            globals.final_coefficients[var] = []
            for eq_coef in globals.equations_coefficients:
                globals.final_coefficients[var].append(eq_coef[var])

        # Separate coefficients for non-'t' variables
        for key in globals.final_coefficients:
            if key != "t":
                globals.other_diff_coeffs.append(globals.final_coefficients[key])
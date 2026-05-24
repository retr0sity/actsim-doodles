import sys
import itertools

# Usage:
# python3 generate_test.py circuit_name num_inputs
#
# Example:
# python3 generate_test.py inv 1
# python3 generate_test.py nand2 2

circuit = sys.argv[1]
num_inputs = int(sys.argv[2])

# -------- Generate .act test file --------
act_filename = f"test_{circuit}.act"
with open(act_filename, "w") as f:
    f.write(f'import "cells.act";\n\n')
    f.write(f'defproc main()\n')
    f.write(f'{{\n')
    if num_inputs == 1:
        f.write(f'    bool in, out;\n')
    else:
        f.write(f'    bool in[{num_inputs}], out;\n')
    f.write(f'    {circuit} inst;\n')
    if num_inputs == 1:
        f.write(f'    inst.in = in;\n')
    else:
        for i in range(num_inputs):
            f.write(f'    inst.in[{i}] = in[{i}];\n')
    f.write(f'    inst.out = out;\n')
    f.write(f'}}\n')

# -------- Generate .script file --------
script_filename = f"test_{circuit}.script"
with open(script_filename, "w") as f:
    f.write(f'echo "Testing {circuit}"\n\n')

    # Initialize inputs to 0
    if num_inputs == 1:
        f.write("set inst.in 0\n")
    else:
        for i in range(num_inputs):
            f.write(f"set inst.in[{i}] 0\n")
    f.write("cycle\n\n")

    # Generate all input combinations
    for combo in itertools.product([0, 1], repeat=num_inputs):
        f.write(f'echo "TEST {combo}"\n')
        for i, val in enumerate(combo):
            if num_inputs == 1:
                f.write(f"set inst.in {val}\n")
            else:
                f.write(f"set inst.in[{i}] {val}\n")
        f.write("cycle\n")
        f.write("get inst.out\n\n")

    f.write('echo "Done."\n')

print(f"Generated {act_filename} and {script_filename}")

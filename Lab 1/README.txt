Ioannis Karkalas - s260194
Georg Brink Dyvad - s224038
Razor Krakar - s260076

Part 1

1. ACT Files

All Part 1 circuits are defined in the following files:

-cells.act – definitions of all production rules: inv, nand2, nor2, inverting C-element (celem2)
-test_inv.act – instantiates the inverter inv i
-test_nand2.act – instantiates nand2
-test_nor2.act – instantiates nor2
-test_celem2.act – instantiates celem2

2. Test Scripts

The simulation scripts for Actsim are:

-test_inv.scr
-test_nand2.scr
-test_nor2.scr
-test_celem2.scr

Each script does the following:

- Watches the input and output ports.
- Sets all input combinations for the circuit.
- Runs cycle after each input change.
- Uses get out to show the output.
- Optionally uses echo to label the test.

3. Running Simulations

To run the simulation on a circuit with its test script:

3.1. Start the simulation with the following command:

actsim <circuit>.act

3.2. At the prompt type:

actsim> source <test_script>.scr

Examples:

-actsim> source test_inv.scr
-actsim> source test_nand2.scr
-actsim> source test_nor2.scr
-actsim> source test_celem2.scr

The script does the following:
- Sets the inputs for the test.
- Runs cycle.
- Displays the output with get out.

CIRCUITS = nand2 nor2 inv c_elem

.PRECIOUS: test_%.script test_%.act

all: $(addprefix results/, $(addsuffix .out, $(CIRCUITS)))

test_inv.script test_inv.act: generate_test.py
	python3 generate_test.py inv 1

test_%.script test_%.act: generate_test.py
	python3 generate_test.py $* 2

results/%.out: cells.act test_%.act test_%.script
	mkdir -p results
	actsim test_$*.act main < test_$*.script > results/$*.out 2>&1

clean:
	rm -f test_*.script test_*.act
	rm -rf results/

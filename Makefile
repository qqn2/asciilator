PYTHON ?= python3
PIP := $(PYTHON) -m pip

.PHONY: help install test demo demo-node clean

help:
	@printf "Targets:\n"
	@printf "  make install  Install asciilator in editable mode\n"
	@printf "  make test     Run unit tests\n"
	@printf "  make demo     Render the generic demo module in svgbob style\n"
	@printf "  make demo-node Render the generic demo module with explicit connection nodes\n"
	@printf "  make clean    Remove generated demo output\n"

install:
	$(PIP) install -e . --break-system-packages

test:
	$(PYTHON) -m unittest discover -s tests

demo:
	asciilator examples/demo.sv --top demo_block --output examples/demo.txt
	@printf "Wrote examples/demo.txt\n"

demo-node:
	asciilator examples/demo.sv --top demo_block --style svgbob-node --output examples/demo-node.txt
	@printf "Wrote examples/demo-node.txt\n"

clean:
	rm -f examples/demo.txt examples/demo-node.txt

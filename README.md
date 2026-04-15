# asciilator

`asciilator` renders simple ASCII module symbols from Verilog/SystemVerilog.

The initial goal is deliberately narrow:

- parse ANSI-style Verilog/SystemVerilog module headers
- place inputs on the left
- place outputs and inouts on the right
- render a monospace block diagram that is suitable for later processing with `svgbob` and `pandoc`

## Example

`svgbob` style:

```text
                           +----------------------+
"clk"          ----------->|                      |-----------> "ready_o"
"rst_n"        ----------->|                      |-----------> "data_o [7:0]"
"data_i [7:0]" ----------->|     "demo_block"     |
"valid_i"      ----------->|                      |
                           +----------------------+
```

`svgbob-node` style:

```text
                           +----------------------+
"clk"          -----------o|                      |o-----------> "ready_o"
"rst_n"        -----------o|                      |o-----------> "data_o [7:0]"
"data_i [7:0]" -----------o|     "demo_block"     |
"valid_i"      -----------o|                      |
                           +----------------------+
```

## Install

```bash
make install
```

This runs:

```bash
python3 -m pip install -e . --break-system-packages
```

## Development

```bash
make test
make demo
```

`make demo` renders the generic example source in [examples/demo.sv](examples/demo.sv) and writes [examples/demo.txt](examples/demo.txt).

## Usage

```bash
asciilator examples/demo.sv
asciilator examples/demo.sv --top demo_block
asciilator examples/demo.sv --output demo.txt
asciilator examples/demo.sv --top demo_block --style svgbob
asciilator examples/demo.sv --top demo_block --style svgbob-node
```

If `--style` is omitted, `asciilator` uses `svgbob` by default.

For `svgbob` compatibility, labels are quoted by default so names containing `_`, brackets, and similar punctuation are preserved more reliably.

## Scope

Current scope:

- Verilog/SystemVerilog only
- ANSI-style module declarations only
- top-level symbol generation only

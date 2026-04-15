from __future__ import annotations

import argparse
from pathlib import Path
import sys

from .parser import parse_modules
from .render import render_module


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Render ASCII module symbols from Verilog/SystemVerilog")
    parser.add_argument("input", help="Verilog/SystemVerilog source file")
    parser.add_argument("--top", default=None, help="Module name to render when the file contains multiple modules")
    parser.add_argument("-o", "--output", default=None, help="Write ASCII output to a file instead of stdout")
    parser.add_argument("--style", choices=("svgbob", "svgbob-node"), default="svgbob",
                        help="ASCII rendering style")
    return parser.parse_args()


def select_module(modules, top_name):
    if not modules:
        return None
    if top_name is None:
        return modules[0]
    for module in modules:
        if module.name == top_name:
            return module
    return None


def main() -> int:
    args = parse_args()
    text = Path(args.input).read_text(encoding="utf-8")
    modules = parse_modules(text)
    module = select_module(modules, args.top)
    if module is None:
        if args.top is None:
            print("No ANSI-style modules found in input", file=sys.stderr)
        else:
            print(f'Module "{args.top}" not found in input', file=sys.stderr)
        return 1

    output = render_module(module, style=args.style)
    if args.output is None:
        print(output)
    else:
        Path(args.output).write_text(output + "\n", encoding="utf-8")
    return 0

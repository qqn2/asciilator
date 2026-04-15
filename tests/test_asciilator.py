import os
import sys
import unittest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from asciilator.parser import parse_modules
from asciilator.render import render_module


class AsciilatorTests(unittest.TestCase):
    def test_parse_systemverilog_module(self):
        text = """
        module demo (
            input logic clk,
            input logic [7:0] data_i,
            output logic ready_o
        );
        endmodule
        """
        modules = parse_modules(text)
        self.assertEqual(1, len(modules))
        self.assertEqual("demo", modules[0].name)
        self.assertEqual(["clk", "data_i", "ready_o"], [port.name for port in modules[0].ports])

    def test_render_module_svgbob(self):
        text = """
        module demo (
            input logic clk,
            output logic ready_o
        );
        endmodule
        """
        module = parse_modules(text)[0]
        rendered = render_module(module, style="svgbob")
        lines = rendered.splitlines()
        self.assertIn('"demo"', rendered)
        self.assertIn('"clk"', rendered)
        self.assertIn("----------->|", rendered)
        self.assertIn('|-----------> "ready_o"', rendered)
        self.assertIn("+----------------------+", rendered)
        self.assertEqual(lines[0].index("+"), lines[1].index("|"))

    def test_render_module_svgbob_node(self):
        text = """
        module demo (
            input logic clk,
            output logic ready_o
        );
        endmodule
        """
        module = parse_modules(text)[0]
        rendered = render_module(module, style="svgbob-node")
        lines = rendered.splitlines()
        self.assertIn("-----------o|", rendered)
        self.assertIn('"clk"', rendered)
        self.assertIn('|o-----------> "ready_o"', rendered)
        self.assertIn("+----------------------+", rendered)
        self.assertEqual(lines[0].index("+"), lines[1].index("|"))


if __name__ == "__main__":
    unittest.main()

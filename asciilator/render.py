from __future__ import annotations

from .parser import Module


def _quote(label: str) -> str:
    if not label:
        return label
    return f'"{label}"'


def _wire(label: str, label_width: int, body: str) -> str:
    if not label:
        return " " * (label_width + len(body))
    return f"{label:<{label_width}}{body}"


def render_module(module: Module, style: str = "svgbob") -> str:
    inputs = [port for port in module.ports if port.direction == "input"]
    outputs = [port for port in module.ports if port.direction in ("output", "inout")]

    left_labels = [_quote(port.label) for port in inputs]
    right_labels = [_quote(port.label) for port in outputs]
    module_label = _quote(module.name)

    left_width = max([len(label) for label in left_labels] + [8])
    right_width = max([len(label) for label in right_labels] + [8])
    box_width = max(len(module_label) + 8, 22)

    if style == "svgbob":
        left_body = " ----------->"
        right_body = "-----------> "
    elif style == "svgbob-node":
        left_body = " -----------o"
        right_body = "o-----------> "
    else:
        raise ValueError(f"Unsupported render style: {style}")

    border_indent = left_width + len(left_body)
    top = f"{' ' * border_indent}+{'-' * box_width}+"
    bottom = top

    rows = max(len(inputs), len(outputs), 3)
    title_row = rows // 2

    lines = [top]
    for index in range(rows):
        left = left_labels[index] if index < len(left_labels) else ""
        right = right_labels[index] if index < len(right_labels) else ""
        center = module_label.center(box_width) if index == title_row else " " * box_width

        left_part = _wire(left, left_width, left_body)
        right_part = f"{right_body}{right}" if right else ""

        lines.append(f"{left_part}|{center}|{right_part}")
    lines.append(bottom)
    return "\n".join(lines)

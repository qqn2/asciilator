from __future__ import annotations

from dataclasses import dataclass
import re


@dataclass
class Port:
    name: str
    direction: str
    data_type: str = ""

    @property
    def label(self) -> str:
        if self.data_type:
            return f"{self.name} {self.data_type}".strip()
        return self.name


@dataclass
class Module:
    name: str
    ports: list[Port]


MODULE_RE = re.compile(
    r"\bmodule\s+([A-Za-z_][A-Za-z0-9_$]*)\s*"
    r"(?:#\s*\((.*?)\))?\s*"
    r"\((.*?)\)\s*;",
    re.S,
)

PORT_RE = re.compile(
    r"^\s*(input|output|inout)\s+"
    r"(?:(wire|reg|logic|signed|unsigned)\s+)*"
    r"((?:\[[^]]+\]\s*)*)"
    r"([A-Za-z_][A-Za-z0-9_$]*)\s*$"
)


def strip_comments(text: str) -> str:
    text = re.sub(r"/\*.*?\*/", lambda m: "".join("\n" if c == "\n" else " " for c in m.group(0)), text, flags=re.S)
    text = re.sub(r"//.*?$", "", text, flags=re.M)
    return text


def normalize_type(tokens: str) -> str:
    return " ".join(tokens.split())


def split_ports(port_block: str) -> list[str]:
    ports = []
    current = []
    depth = 0
    for char in port_block:
        if char in "([{":
            depth += 1
        elif char in ")]}":
            depth = max(0, depth - 1)
        if char == "," and depth == 0:
            item = "".join(current).strip()
            if item:
                ports.append(item)
            current = []
            continue
        current.append(char)
    tail = "".join(current).strip()
    if tail:
        ports.append(tail)
    return ports


def parse_port(port_text: str) -> Port | None:
    port_text = " ".join(port_text.split())
    match = PORT_RE.match(port_text)
    if not match:
        return None
    direction = match.group(1)
    packed_range = normalize_type(match.group(3) or "")
    name = match.group(4)
    return Port(name=name, direction=direction, data_type=packed_range)


def parse_modules(text: str) -> list[Module]:
    cleaned = strip_comments(text)
    modules = []
    for match in MODULE_RE.finditer(cleaned):
        name = match.group(1)
        port_block = match.group(3)
        ports = []
        for port_text in split_ports(port_block):
            port = parse_port(port_text)
            if port is not None:
                ports.append(port)
        modules.append(Module(name=name, ports=ports))
    return modules

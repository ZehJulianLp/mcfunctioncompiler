
from pathlib import Path

from mcfc.tokens import tokenize
from mcfc.parser import parse


def read_file(file_path: Path) -> str:
    with open(file_path, "r") as f:
        return f.read()


def compile_mcfunction(input_file: Path, output_file: Path) -> None:
        print(f"Compiling {input_file} to {output_file}")
        content = read_file(input_file)
        tokens = tokenize(content)
        parsed = parse(tokens)
        print(f"Tokens of {input_file}:\n{tokens}")
        print(f"Parsed of {input_file}:\n{parsed}")
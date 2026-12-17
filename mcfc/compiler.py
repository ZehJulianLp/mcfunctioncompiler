
from pathlib import Path
import subprocess
import tempfile
from mcfc.tokens import tokenize
from mcfc.parser import parse
from .backend.x86_64 import generate


def read_file(file_path: Path) -> str:
    with open(file_path, "r") as f:
        return f.read()


def compile_mcfunction(input_file: Path, output_file: Path) -> None:
    print(f"Compiling {input_file} to {output_file}")

    content = read_file(input_file)
    tokens = tokenize(content)
    parsed = parse(tokens)
    generated_code = generate(parsed)

    with tempfile.TemporaryDirectory() as temp_dir:
        asm_file = Path(temp_dir) / "program.asm"
        obj_file = Path(temp_dir) / "program.o"

        # Write assembly
        asm_file.write_text(generated_code, encoding="utf-8")

        # Assemble
        subprocess.run(
            ["nasm", "-f", "elf64", asm_file, "-o", obj_file],
            check=True
        )

        # Link
        subprocess.run(
            ["ld", obj_file, "-o", output_file],
            check=True
        )

    print(f"Tokens of {input_file}:\n{tokens}")
    print(f"Parsed of {input_file}:\n{parsed}")
    print(f"Generated code for {input_file}:\n{generated_code}")
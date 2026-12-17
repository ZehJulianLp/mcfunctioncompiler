import argparse
from . import compiler
from pathlib import Path


def main(args=None):
    arg_parser = argparse.ArgumentParser(
        prog="mcfc",
        description="Compile Minecraft function files into native executables."
    )

    arg_parser.add_argument(
        "input_file",
        type=Path,
        help="The input .mcfunction file to compile"
    )

    arg_parser.add_argument(
        "-o",
        "--output",
        dest="output_file",
        type=Path,
        default=Path("a.out"),
        help="The output executable file (default: a.out)"
    )

    arguments = arg_parser.parse_args(args)
    compiler.compile_mcfunction(arguments.input_file, arguments.output_file)


if __name__ == "__main__":
    main()
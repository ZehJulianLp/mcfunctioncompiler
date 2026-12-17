# MCFunction Compiler (mcfc)

**What if you could run a Minecraft function straight from a Linux terminal?**

`mcfc` is an experimental compiler written in Python. It translates a small subset of Minecraft Java Edition’s `.mcfunction` syntax into native x86-64 Linux executables. The resulting programs run without Minecraft, Java, or Python.

The first working command is `say`. Here’s the entire [Hello World program](examples/hello.mcfunction).

```mcfunction
say Hello, World!
```

## Quick start

Build on **x86-64 Linux** with Python 3.10 or newer, NASM, and GNU `ld` (part of Binutils). The compiler uses only the Python standard library.

On Fedora, install the tools and clone the repository.

```sh
sudo dnf install git python3 nasm binutils
git clone https://github.com/ZehJulianLp/mcfunctioncompiler.git
cd mcfunctioncompiler
```

Run the compiler from the repository root. It prints the tokens, parsed commands, and generated assembly so you can follow the build.

```sh
python3 -m mcfc examples/hello.mcfunction -o hello
```

Run the resulting executable.

```console
$ ./hello
Hello, World!
```

Omit `-o` to write the executable to `a.out`. Use `python3 -m mcfc --help` for all options.

## Command support

| Input | Current behavior |
| --- | --- |
| `say <message>` | Writes the literal message to stdout as UTF-8, followed by a newline. |
| Blank lines and lines starting with `#` | Skipped. A `#` inside a message stays in the output. |
| `scoreboard players set`, `add`, `remove` | Parsed into AST nodes. The backend emits assembly comments only. |
| `function <name>` | Parsed, then rejected during code generation with `NotImplementedError`. |

> [!IMPORTANT]
> The [scoreboard example](examples/scoreboard.mcfunction) compiles and prints its start and finish messages. **The arithmetic has no effect yet.**

## From `say` to a Linux syscall

This project started as a way to learn compiler design by following one Minecraft command all the way to the CPU.

1. The [tokenizer](mcfc/tokens.py) splits each line into a command and its arguments, keeping the original line number.
2. The [parser](mcfc/parser.py) builds an ordered list of [AST nodes](mcfc/ast_nodes.py). The example becomes `SayCommand(line_number=1, message='Hello, World!')`.
3. The [x86-64 backend](mcfc/backend/x86_64.py) stores the message in `.rodata` and emits a call to `print_string`. The routine uses the Linux `write` syscall to send 14 bytes to stdout, including the newline.
4. The [compiler](mcfc/compiler.py) runs NASM to create an ELF64 object file and GNU `ld` to link the executable. It cleans up the temporary assembly and object files after the build.

You can inspect both the message bytes and the instructions in the executable you just built.

```sh
objdump -s -j .rodata hello
objdump -d -M intel hello
```

## Next up

- Declare scoreboard objectives with `scoreboard objectives add <name> dummy`.
- Allocate a 32-bit score for each player and objective pair.
- Generate native instructions for `set`, `add`, and `remove`.

## License

[MIT](LICENSE) © 2026 Julian

The first bug report was [error: no code](https://github.com/ZehJulianLp/mcfunctioncompiler/issues/1). We now have code.

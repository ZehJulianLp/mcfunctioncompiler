from ..ast_nodes import ASTNode, SayCommand, FunctionCommand, ScoreboardCommand


def generate(ast_nodes: list[ASTNode]) -> str:
    rodata_section = [
        "section .rodata"
    ]

    text_section = [
        "section .text",
        "    global _start",
        "",
        "_start:"
    ]

    for node in ast_nodes:
        match node:
            case SayCommand():
                # Generate assembly for say command
                message = node.message.encode("utf-8") + b"\n"
                rodata_section.append(f"msg_{node.line_number}: db {', '.join(str(b) for b in message)}")
                text_section.append(f"    mov rdi, msg_{node.line_number}")
                text_section.append(f"    mov rsi, {len(message)}")  # NEU
                text_section.append("    call print_string")
            case ScoreboardCommand():
                # Generate assembly for scoreboard command
                text_section.append(f"    ; Scoreboard command on line {node.line_number}")
                text_section.append(f"    ; Operation: {node.operation}, Player: {node.player}, Objective: {node.objective}, Value: {node.value}")
            case _:
                raise NotImplementedError(
                    f"Unsupported AST node: {type(node).__name__}"
                )

    # Add exit syscall
    text_section.append("    mov rax, 60")
    text_section.append("    mov rdi, 0")
    # Add print_string function
    text_section.append("    syscall")
    text_section.extend([
        "",
        "print_string:",
        "    mov rdx, rsi",
        "    mov rsi, rdi",
        "    mov rdi, 1",
        "    mov rax, 1",
        "    syscall",
        "    ret",
    ])

    # Combine sections
    assembly_code = "\n".join(rodata_section + [""] + text_section) + "\n"

    # Return assembly code
    return assembly_code
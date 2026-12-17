from .ast_nodes import (
    ASTNode,
    SayCommand,
    FunctionCommand,
    ScoreboardCommand,
)


# Main parser
def parse(tokens: list[tuple[int, str, str]]) -> list[ASTNode]:
    ast_nodes = []

    for line_number, command, arguments in tokens:
        match command:
            case "say":
                node = parse_say(line_number, arguments)

            case "function":
                node = parse_function(line_number, arguments)

            case "scoreboard":
                node = parse_scoreboard(line_number, arguments)

            case _:
                raise ValueError(
                    f"Unknown command '{command}' on line {line_number}"
                )

        ast_nodes.append(node)

    return ast_nodes


# Say command
def parse_say(line_number: int, arguments: str) -> SayCommand:
    return SayCommand(line_number=line_number, message=arguments)


# Function command
def parse_function(line_number: int, arguments: str) -> FunctionCommand:
    return FunctionCommand(line_number=line_number, function_name=arguments)


# Scoreboard commands
def parse_scoreboard(line_number: int, arguments: str) -> ScoreboardCommand:
    match arguments.split():
        case ["players", ("set" | "add" | "remove") as operation, player, objective, value]:
            return ScoreboardCommand(
                line_number=line_number,
                operation=operation,
                player=player,
                objective=objective,
                value=int(value)
            )
        case _:
            raise ValueError(
                f"Invalid scoreboard command on line {line_number}: {arguments}"
            )

from dataclasses import dataclass

@dataclass
class ASTNode:
    line_number: int

@dataclass
class SayCommand(ASTNode):
    message: str

@dataclass
class FunctionCommand(ASTNode):
    function_name: str

@dataclass
class ScoreboardCommand(ASTNode):
    operation: str
    player: str
    objective: str
    value: int


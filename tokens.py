from enum import Enum, auto

class TokenType(Enum):
    MAKE = auto()
    SAY = auto()
    IF = auto()
    OTHERWISE = auto()
    REPEAT = auto()
    UNTIL = auto()
    END = auto()

    PLUS = auto()
    MINUS = auto()
    TIMES = auto()
    BIGGER = auto()
    SMALLER = auto()
    IS = auto()

    EQUALS = auto()
    LEFT_PAREN = auto()
    RIGHT_PAREN = auto()

    NUMBER = auto()
    STRING = auto()
    NAME = auto()

    NEWLINE = auto()
    EOF = auto()

class Token:
    def __init__(self, type, text, value, line):
        self.type = type
        self.text = text
        self.value = value
        self.line = line

    def __repr__(self):
        return f"{self.type.name} '{self.text}"
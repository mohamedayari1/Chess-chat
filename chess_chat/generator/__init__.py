from typing import TypeVar
from chess_chat.generator.base import BaseGenerator
from chess_chat.generator.random import RandomGenerator

GeneratorT = TypeVar("GeneratorT",bound=BaseGenerator)
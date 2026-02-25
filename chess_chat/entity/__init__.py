from typing import TypeVar
from chess_chat.entity.base import BaseEntity
from chess_chat.entity.output import Entity

EntityT = TypeVar('EntityT',bound=BaseEntity)
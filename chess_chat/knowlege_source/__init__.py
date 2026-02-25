from typing import TypeVar
from chess_chat.knowlege_source.base import BaseKnowledgeSource
from chess_chat.knowlege_source.cursing import CursingKS
from chess_chat.knowlege_source.greeting import GreetingKS
from chess_chat.knowlege_source.list import ListKS
from chess_chat.knowlege_source.wiki import WikiOpeningKS
from chess_chat.knowlege_source.none import NoneKS

KnowledgeSourceT = TypeVar('KnowledgeSourceT',bound=BaseKnowledgeSource)
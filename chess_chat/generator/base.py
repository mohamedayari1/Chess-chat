from abc import ABC, abstractmethod
from typing import Generic
from chess_chat.entity.output import Entity
from chess_chat.knowlege_source.base import BaseKnowledgeSource

from chess_chat.message import  MessageT

class BaseGenerator(ABC,Generic[MessageT]):
    """
    Abstract base class for response generators.

    This class defines the interface for all response generators. 
    Subclasses should implement the `generate_response` method.
    """

    @classmethod
    @abstractmethod
    def generate_response(cls, message: MessageT, knowledge_source: BaseKnowledgeSource, entities: list[Entity]) -> str:
        """
        Generate a response based on the given message, knowledge source, and entities.

        Parameters:
        - message (Message): The input message.
        - knowledge_source (BaseKnowledgeSource): The source of knowledge to generate a response.
        - entities (list[Entity]): List of entities extracted from the message.

        Returns:
        - str: The generated response.
        """
        pass
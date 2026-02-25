from abc import ABC, abstractmethod


from chess_chat.message import MessageT
from typing import Generic, Iterable


class BaseKnowledgeSource(ABC, Generic[MessageT]):
    """
    Abstract base class representing a knowledge source.

    A knowledge source serves as a store of information that the chat system can refer to when generating responses.
    It could be a database, a list of facts, or any other kind of information repository. The `BaseKnowledgeSource` 
    class provides a skeleton for more specific implementations of knowledge sources.

    This class is intended to be subclassed to implement specific knowledge retrieval and manipulation mechanisms 
    based on the chat message.

    Inherits:
        ABC: Ensures the class can't be instantiated and must be subclassed.
        Generic[MessageT]: Makes the class generic over the message type.

    Methods:
        fetch(message: MessageT) -> 'BaseKnowledgeSource': Retrieve a specific piece of knowledge based on the message.
        get_knowledge() -> Iterable: Return the entire knowledge or a subset of it.
        search(message: MessageT): Search within the knowledge source based on the message. (Placeholder for now)
    """

    @classmethod
    @abstractmethod
    def fetch(cls, message: MessageT) -> 'BaseKnowledgeSource':
        """
        Retrieve a specific piece of knowledge based on the provided message.

        Subclasses should implement this method to return relevant information from the knowledge source based on the
        content or context of the provided message.

        Args:
            message (MessageT): The message based on which knowledge needs to be fetched.

        Returns:
            BaseKnowledgeSource: The specific knowledge related to the message.
        """
        pass

    @abstractmethod
    def get_knowledge(self) -> Iterable:
        """
        Return the entire knowledge or a subset of it.

        This can be used, for instance, when generating a response and the system needs to refer to multiple pieces 
        of information from the knowledge source.

        Returns:
            Iterable: The knowledge data, could be in the form of a list, set, etc.
        """
        pass

    def search(self, message: MessageT) -> None:
        """
        Search within the knowledge source based on the provided message.

        This is a placeholder method in the base class. Subclasses can implement specific search logic based on the 
        structure and nature of their knowledge sources.

        Args:
            message (MessageT): The message based on which a search will be performed.
        """
        pass

        
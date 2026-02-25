from abc import ABC
from chess_chat.knowlege_source.base import BaseKnowledgeSource
from chess_chat.message import MessageT

class ListKS(BaseKnowledgeSource):
    """
    A knowledge source based on a list of predefined responses.

    `ListKS` represents a simple knowledge source that uses a tuple of predefined responses. The idea behind this
    knowledge source is to provide a straightforward way to offer fixed responses to user queries. It is suitable for
    scenarios where dynamic, context-driven responses are not necessary.

    This class inherits from `BaseKnowledgeSource` and provides concrete implementations for the abstract methods.
    
    Attributes:
        RESPONSES (tuple): A static tuple containing predefined responses.
    
    Methods:
        fetch(message: MessageT) -> 'ListKS': Retrieve an instance of `ListKS`. This is essentially a no-op in the context of a list-based KS.
        get_knowledge() -> list[str]: Return the list of predefined responses.
    """

    RESPONSES : tuple

    @classmethod
    def fetch(cls, message: MessageT) -> 'ListKS':
        """
        Retrieve an instance of `ListKS`.

        Given that `ListKS` uses a static list of responses, the message doesn't impact what is fetched. Every fetch 
        operation returns a new instance of `ListKS`.

        Args:
            message (MessageT): The message based on which knowledge needs to be fetched.

        Returns:
            ListKS: An instance of `ListKS`.
        """
        return cls()

    def get_knowledge(self) -> list[str]:
        """
        Return the list of predefined responses.

        Returns:
            list[str]: The list of predefined responses available in the `RESPONSES` attribute.
        """
        return self.RESPONSES

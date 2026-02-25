from abc import ABC, abstractmethod
from typing import Generic
from chess_chat.message import MessageT
class BaseIntent(ABC, Generic[MessageT]):
    """
    Abstract base class representing a general intent.

    Intents encapsulate a purpose or goal expressed in a user's message. For example, in the 
    phrase "What's the weather?", the intent is to know the weather. The `BaseIntent` class serves as 
    a basic implementation providing a default name and processing checks.

    This class is intended to be subclassed for creating specific intents with more complex 
    logic and processing rules.

    Inherits:
        ABC: Ensures the class can't be instantiated and must be subclassed.
        Generic[MessageT]: Makes the class generic over the message type.

    Methods:
        name() -> str: Returns the name of the intent.
        confidence_score(message: MessageT) -> float: Provides a score indicating how confident 
                                                    the intent is in processing a given message.
        can_process(message: MessageT) -> bool: Checks if the intent can process a given message.
    """

    @classmethod
    def name(cls) -> str:
        """
        Retrieves the name of the intent based on its class name.

        By default, this returns the lowercase class name. Subclasses may override 
        this method if a different naming convention is desired.

        Returns:
            str: The name of the intent.
        """
        return cls.__name__

    @classmethod
    def confidence_score(cls, message: MessageT) -> float:
        """
        Provides a score indicating how confident the intent is in processing a given message.

        This base implementation always returns a confidence of 1, indicating full confidence. 
        Subclasses should override this method to provide more nuanced scoring based on the message.

        Args:
            message (MessageT): The message to check.

        Returns:
            float: Confidence score between 0 (not confident) and 1 (fully confident).
        """
        return 1

    @classmethod
    def can_process(cls, message: MessageT) -> bool:
        """
        Checks if the intent can process a given message.

        In the base implementation, this always returns `True`, allowing all messages to be processed.
        Subclasses should override this method to apply specific checks on the message.

        Args:
            message (MessageT): The message to check.

        Returns:
            bool: `True` if the intent can process the message, otherwise `False`.
        """
        return True

    

from abc import ABC, abstractmethod

from chess_chat.intent.base import BaseIntent
class BaseIntentDetectionPolicy(ABC):
    """
    An abstract base class representing the policy for detecting the intent of a given message.

    The purpose of this class is to define a contract that all intent detection policies should adhere to.
    Any specific policy implementation should inherit from this class and implement the abstract methods.

    Methods:
    --------
    detect(message: Any) -> BaseIntent:
        Detects the intent of the given message and returns an instance or class of `BaseIntent`.
    """
    
    @abstractmethod
    def detect(self,message)-> BaseIntent:
        """
        Detects the intent of the provided message.

        This method should be implemented by subclasses to return an appropriate `BaseIntent`
        based on the content, context, or other properties of the given message.

        Parameters:
        -----------
        message : Any
            The input message whose intent needs to be detected.

        Returns:
        --------
        BaseIntent
            An instance or class representing the detected intent of the message.
        """        
        pass
    
    
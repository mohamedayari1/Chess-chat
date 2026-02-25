from typing import Generic
from chess_chat.component import Component
from chess_chat.message import MessageT
from chess_chat.policy.intent_detection.base import BaseIntentDetectionPolicy

class Chatbot(Generic[MessageT], BaseIntentDetectionPolicy):
    """
    A generic chatbot implementation that uses intent detection to generate appropriate responses for incoming messages.
    
    The chatbot detects the intent of incoming messages and then generates a response based on the 
    associated component for the detected intent.
    
    Attributes:
    -----------
    name : str
        Name of the chatbot.
    components : dict[str, Component]
        Dictionary mapping intent names to their corresponding components.

    Methods:
    --------
    detect(message: MessageT) -> Component:
        Detects the intent of the given message and returns the associated component.
    generate_response(message: MessageT) -> str:
        Generates a response for the given message by detecting its intent and using the associated component.
    """
    
    def __init__(self, name: str, components: dict[str, Component]) -> None:
        """
        Initializes the Chatbot with a name and a dictionary of components.

        Parameters:
        -----------
        name : str
            Name of the chatbot.
        components : dict[str, Component]
            Dictionary mapping intent names to their corresponding components.
        """
        self.name = name
        self.components = components
        
    def detect(self, message: MessageT) -> Component:
        """
        Detects the intent of the provided message using the underlying intent detection policy and returns 
        the component associated with the detected intent.

        Parameters:
        -----------
        message : MessageT
            The input message whose intent needs to be detected.

        Returns:
        --------
        Component
            The component associated with the detected intent.
        """
        intent = super().detect(message)
        component = self.components[intent.name()]
        return component
    
    def generate_response(self, message: MessageT) -> str:
        """
        Generates a response for the given message by detecting its intent and then using the associated 
        component to generate the response.

        Parameters:
        -----------
        message : MessageT
            The input message for which a response needs to be generated.

        Returns:
        --------
        str
            The generated response.
        """
        component = self.detect(message)
        return component.generate_response(message)

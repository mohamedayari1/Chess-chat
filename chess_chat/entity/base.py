from abc import ABC
from typing import Generic


from chess_chat.entity.output import Entity
from chess_chat.message import MessageT

class BaseEntity(Generic[MessageT]):
    """
    Represents a base entity that provides mechanisms for entity extraction from messages. 

    BaseEntity is an abstract base class meant to be subclassed by other specific entity classes. 
    Each subclass should provide a mechanism to extract specific entities from a given message.
    
    Attributes:
        message (MessageT): The type of message this entity can work with.
        
    Methods:
        name() -> str:
            Provides the standardized name of the entity, typically derived from the class name.

        extract(message: MessageT) -> list[Entity]:
            Extracts specific entities from the given message. By default, this returns an empty list, 
            and should be overridden by subclasses to provide specific extraction functionality.
    """

    @classmethod
    def name(cls) -> str:
        """
        Retrieves a standardized name for the entity. 

        This method returns the lowercased class name as the entity's name by default.
        
        Returns:
            str: The name of the entity.
        """
        return cls.__name__.lower()

    def extract(self, message:MessageT) -> list[Entity]:
        """
        Extracts entities from the given message based on the defined mechanism for this entity.
        
        This base method provides a default implementation that simply returns an empty list. 
        Subclasses should override this method to implement specific extraction logic for the desired entities.

        Args:
            message (MessageT): The message from which to extract entities.

        Returns:
            list[Entity]: A list of detected entities from the message. By default, this is an empty list.
        """
        return []

    

from chess_chat.entity.base import BaseEntity
from typing import Generic, Type
from chess_chat.entity.output import Entity
from chess_chat.generator.base import BaseGenerator
from chess_chat.intent.base import BaseIntent
from chess_chat.knowlege_source.base import BaseKnowledgeSource
from chess_chat.message import MessageT

class Component(Generic[MessageT]):
    """
    Represents a chatbot component that integrates intent recognition, entity extraction, knowledge sourcing, and response generation.

    Attributes:
        intent (Type[BaseIntent]): The mechanism used to detect the intent of a message.
        generator (Type[BaseGenerator]): The mechanism used to generate responses.
        entity_categories (list[BaseEntity], optional): A list of possible entity categories that can be extracted from messages.
        knowledge_source (Type[BaseKnowledgeSource], optional): The mechanism used to fetch relevant knowledge based on the message.
    """
    def __init__(self,
                 intent:Type[BaseIntent],
                 generator:Type[BaseGenerator],
                 entity_categories:list[BaseEntity]=[],
                 knowledge_source:Type[BaseKnowledgeSource]=None) -> None:
        
        """
        Initializes a new instance of the Component class.

        Args:
            intent (Type[BaseIntent]): The intent recognition mechanism.
            generator (Type[BaseGenerator]): The response generation mechanism.
            entity_categories (list[BaseEntity], optional): List of entities to be detected. Defaults to an empty list.
            knowledge_source (Type[BaseKnowledgeSource], optional): The knowledge sourcing mechanism. Defaults to None.
        """
        self.intent = intent
        self.generator = generator
        self.entity_categories = entity_categories
        self.knowledge_source = knowledge_source
        
        
        
    def name(self) -> str:
        """
        Retrieves the name of the intent associated with the component.

        Returns:
            str: The name of the intent.
        """
        self.intent.name()
        
    def confidence_score(self,message:MessageT) -> float:
        """
        Computes the confidence score of the intent for the given message.

        Args:
            message (MessageT): The message to be evaluated.

        Returns:
            float: The confidence score of the intent for the message.
        """
        return self.intent.confidence_score(message)
    
    def can_process(self,message:MessageT) -> bool:
        
        """
        Determines whether the component is capable of processing the given message.

        Args:
            message (MessageT): The message to be checked.

        Returns:
            bool: True if the component can process the message, False otherwise.
        """
        
        return self.intent.can_process(message)

    
    def fetch_knowledge_source(self,message:MessageT) -> BaseKnowledgeSource | None:
        """
        Fetches the relevant knowledge for the given message, if available.

        Args:
            message (MessageT): The message for which to fetch knowledge.

        Returns:
            BaseKnowledgeSource | None: The relevant knowledge source or None if not available.
        """
        if self.knowledge_source:
            return self.knowledge_source.fetch(message)
        return None
    
    def extract_entities(self,message:MessageT) -> list[Entity]:
        """
        Extracts entities from the given message based on the specified entity categories.

        Args:
            message (MessageT): The message from which to extract entities.

        Returns:
            list[Entity]: A list of detected entities from the message.
        """
        entity_list = []
        for entity_cotegory in self.entity_categories:
            entity_list.extend(entity_cotegory.extract(message))
        return entity_list
   
    def generate_response(self,message:MessageT) -> str:
        """
        Generates a response for the given message based on the recognized intent, extracted entities, and available knowledge.

        Args:
            message (MessageT): The message for which to generate a response.

        Returns:
            str: The generated response.
        """
        if self.can_process(message):
            knowledge_source = self.fetch_knowledge_source(message)
            entities = self.extract_entities(message)
            return self.generator.generate_response(message,knowledge_source,entities)
    
            
            
        
        
    
    
    
    
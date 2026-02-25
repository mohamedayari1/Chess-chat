from typing import TypeVar,Type
from dataclasses import dataclass, field
from chess_chat.chatbot import Chatbot
from chess_chat.component import Component
from chess_chat.entity import EntityT
from chess_chat.generator import GeneratorT
from chess_chat.intent import IntentT
from chess_chat.knowlege_source import KnowledgeSourceT
from chess_chat.message import MessageT
from chess_chat.message.base import BaseMessage
from chess_chat.policy.intent_detection.base import BaseIntentDetectionPolicy
from chess_chat.policy.intent_detection.best_match import BestMatchPolicy


IntentDetectionPolicyT = TypeVar("IntentDetectionPolicyT" , bound= BaseIntentDetectionPolicy)



@dataclass
class ChatbotBuilder:
    """
    A builder class for constructing chatbots with various components.
    
    Attributes:
        name (str): The name of the chatbot.
        chatbot (ChatBot): The chatbot instance.
        message (Type[MessageT]): The 
        intents (dict[str, Type[IntentT]]): A dictionary of intents with intent names as keys.
        entities (dict[str, Type[EntityT]]): A dictionary of entities with entity names as keys.
        knowledge_sources (dict[str, Type[KnowledgeSourceT]]): A dictionary of knowledge sources with class names as keys.
        generators (dict[str, Type[GeneratorT]]): A dictionary of generators with class names as keys.
        intent_detection_policy (Type[IntentDetectionPolicyT]): The intent detection policy for the chatbot, defaulting to BestMatchPolicy.
        components (dict[str, Component]): A dictionary of components with intent names as keys.
    """
    
    name: str = ""
    chatbot: Chatbot = None
    message: Type[MessageT] = BaseMessage
    intents: dict[str, Type[IntentT]] = field(default_factory=dict)
    entities: dict[str, Type[EntityT]] = field(default_factory=dict)
    knowledge_sources: dict[str, Type[KnowledgeSourceT]] = field(default_factory=dict)
    generators: dict[str, Type[GeneratorT]] = field(default_factory=dict)
    intent_detection_policy: Type[IntentDetectionPolicyT] = field(default_factory=BestMatchPolicy)
    components: dict[str, Component] = field(default_factory=dict)

    def reset(self) -> 'ChatbotBuilder':
        """
        Resets the builder to its initial state.
        
        Returns:
            ChatbotBuilder: The reset builder instance.
        """
        
        self.chatbot = None
        self.name = None
        self.intents = dict()
        self.entities = dict()
        self.knowledge_sources = dict()
        self.generators = dict()
        self.components = dict()
        self.intent_detection_policy = None
        return self

    def set_name(self, name: str) -> 'ChatbotBuilder':
        """
        Sets the name of the chatbot.
        
        Args:
            name (str): The name to set for the chatbot.
            
        Returns:
            ChatbotBuilder: The builder instance with the updated name.
        """
        self.name = name
        return self
    
    def set_message(self, message: Type[MessageT]) -> 'ChatbotBuilder':
        """
        Sets the message type that the chatbot will handle.

        Args:
            message (Type[MessageT]): The message type to set for the chatbot

        Raises:
            PermissionError: Raised when the message type is set after adding the chatbot components
        
        Returns:
            ChatbotBuilder: The builder instance with the updated message type.
        """
        
        self.message = message
        if self.components :
            raise PermissionError("You can't set message after adding components !")
        return self

    def _add_intent(self, intent: Type[IntentT]) -> None:
        """
        Adds an intent to the chatbot.
        
        Args:
            intent (Type[IntentT]): The intent class to add.
        """
        self.intents[intent.name()] = intent

    def _add_entity(self, entity: Type[EntityT]) -> None:
        """
        Adds an entity to the chatbot.
        
        Args:
            entity (Type[EntityT]): The entity class to add.
        """
        self.entities[entity.name()] = entity

    def _add_knowledge_source(self, knowledge_source: Type[KnowledgeSourceT]) -> None:
        """
        Adds a knowledge source to the chatbot.
        
        Args:
            knowledge_source (Type[KnowledgeSourceT]): The knowledge source class to add.
        """
        self.knowledge_sources[knowledge_source.__name__] = knowledge_source

    def _add_generator(self, generator: Type[GeneratorT]) -> None:
        """
        Adds a generator to the chatbot.
        
        Args:
            generator (Type[GeneratorT]): The generator class to add.
        """
        self.generators[generator.__name__] = generator

    def set_intent_detection_policy(self, intent_detection_policy: Type[IntentDetectionPolicyT]) -> 'ChatbotBuilder':
        """
        Sets the intent detection policy for the chatbot.
        
        Args:
            intent_detection_policy (Type[IntentDetectionPolicyT]): The intent detection policy class to set.
            
        Returns:
            ChatbotBuilder: The builder instance with the updated intent detection policy.
        """
        self.intent_detection_policy = intent_detection_policy
        return self

    def add_component(self, intent: Type[IntentT], generator: Type[GeneratorT], knowledge_source: Type[KnowledgeSourceT]=None, entities: list[Type[EntityT]]=[]) -> 'ChatbotBuilder':
        """
        Adds a component to the chatbot, which includes an intent, entities, a knowledge source, and a generator.
        
        Args:
            intent (Type[IntentT]): The intent class for the component.
            entities (list[Type[EntityT]]): A list of entity classes for the component.
            knowledge_source (Type[KnowledgeSourceT]): The knowledge source class for the component.
            generator (Type[GeneratorT]): The generator class for the component.
            
        Returns:
            ChatbotBuilder: The builder instance with the added component.
        """
        
        self._add_intent(intent)
        for entity in entities:
            self._add_entity(entity)
        self._add_knowledge_source(knowledge_source)
        self._add_generator(generator)
        self.components[intent.name()] = Component[self.message](intent, generator, entities, knowledge_source) 
        return self
    
    def build(self):
        """
        Constructs and returns a chatbot instance using the configurations set in the builder.

        The method will dynamically create a new chatbot class based on the message type 
        and intent detection policy specified in the builder. The chatbot is then 
        instantiated with the set name and components.

        Raises:
            ValueError: If the chatbot's name has not been set prior to building.

        Returns:
            Chatbot: An instance of the constructed chatbot with the specified configurations.
        """
        if self.name:
            class ChatBotProduct(Chatbot[self.message],self.intent_detection_policy):
                pass 
            
            return  ChatBotProduct(self.name,self.components)
        else :
            raise ValueError("chatbot name is not set! builder.set_name({bot_name})")
        
        
        
        

    
    


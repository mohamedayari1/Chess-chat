
from collections.abc import Mapping
from chess_chat.entity import Entity

from chess_chat.generator.base import BaseGenerator
from chess_chat.knowlege_source.base import BaseKnowledgeSource
from typing import Any
import numpy as np 


class RandomGenerator(BaseGenerator):
    """
    Represents a generator that produces random responses based on a provided knowledge source.

    `RandomGenerator` selects a response at random from the available knowledge. If the knowledge 
    source provides a mapping (e.g., a dictionary), the generator selects a response from its values.

    Note:
        This generator requires the presence of the `np` module (numpy) for random selection.

    Inherits:
        BaseGenerator: The base class for generators in the system.
    
    Methods:
        generate_response(message: Any, knowledge_source: BaseKnowledgeSource, entities: list[Entity]) -> str:
            Produces a random response from the provided knowledge source based on the given message and entities.
    """

    @classmethod
    def generate_response(cls, message: Any,
                          knowledge_source: BaseKnowledgeSource,
                          entities: list[Entity]) -> str:
        """
        Generates a random response based on the provided knowledge source.
        
        If the knowledge source provides a mapping (e.g., dictionary), this method selects a response 
        from its values. If the knowledge source is empty, a ValueError is raised.

        Args:
            message (Any): The incoming message for which a response is to be generated.
            knowledge_source (BaseKnowledgeSource): The source of knowledge from which responses can be selected.
            entities (list[Entity]): A list of detected entities from the message.

        Returns:
            str: A randomly selected response from the knowledge source.

        Raises:
            ValueError: If the provided knowledge source is empty.

        Requires:
            `np` module (numpy) for random selection.
        """

        knowledge = knowledge_source.get_knowledge()
        if isinstance(knowledge, Mapping):
            knowledge = knowledge.values()
        if not knowledge:
            raise ValueError("Empty knowledge source!")
        knowledge = list(knowledge)
        return np.random.choice(knowledge)

    
        
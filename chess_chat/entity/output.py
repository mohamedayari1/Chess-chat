from dataclasses import dataclass, field

@dataclass
class Entity:
    """
    Represents an entity extracted from a message or text.

    An entity is a piece of data extracted from a message that holds some specific meaning or value. 
    For example, in the phrase "Schedule a meeting for tomorrow", "tomorrow" can be an entity that refers 
    to a date. The Entity class provides essential information about an extracted entity, 
    including its textual representation, category, position in the message, and confidence in the extraction.

    Attributes:
        text (str): The actual text of the extracted entity.
        category (str): The category or type of the entity (e.g., "date", "person", "location").
        offset (int): The start position of the entity within the original message or text.
        length (int): The length of the entity's text.
        confidenceScore (float): A score representing the confidence of the entity extraction. A value closer to 1.0 
                                 indicates higher confidence, while closer to 0.0 indicates lower confidence.

    Note:
        `confidenceScore` is typically provided by an entity extraction tool or algorithm and 
        may not always be available depending on the extraction method used.
    """

    text: str
    category: str
    offset: int
    length: int
    confidenceScore: float
    extraInformation: field(default_factory=dict)

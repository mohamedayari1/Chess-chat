from chess_chat.component import Component
from chess_chat.intent.base import BaseIntent
from chess_chat.policy.intent_detection.base import BaseIntentDetectionPolicy



class BestMatchPolicy(BaseIntentDetectionPolicy):
    """
    An implementation of the intent detection policy that selects the intent with the highest confidence score.
    
    This policy checks each component's confidence score for a given message and picks the intent
    associated with the highest confidence score. If multiple intents have the same highest score, 
    it picks the first one it encounters.
    
    Attributes:
    -----------
    components : dict
        A dictionary of components, where the key is a unique identifier and the value is an instance of `Component`.
        
    Methods:
    --------
    detect(message: Any) -> BaseIntent:
        Detects the intent of the given message based on the confidence scores of the components and returns
        the intent with the highest score.
    """    
    def detect(self, message) -> BaseIntent:
        """
        Detects the intent of the provided message based on the confidence scores of the components.

        This method checks each component's confidence score for the provided message and returns 
        the intent associated with the highest confidence score. If multiple intents have the same 
        highest score, it returns the first one it encounters.

        Parameters:
        -----------
        message : Any
            The input message whose intent needs to be detected.

        Returns:
        --------
        BaseIntent
            The detected intent with the highest confidence score for the given message.
        """        
        max_confidence = 0  # Start with the lowest confidence value
        best_intent = None  # This will store the intent with the highest confidence
        components:list[Component] = self.components.values()
        for component in components:
            current_confidence = component.confidence_score(message)
            if current_confidence > max_confidence:
                max_confidence = current_confidence
                best_intent = component.intent

        return best_intent
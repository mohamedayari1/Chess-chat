from chess_chat.knowlege_source.base import BaseKnowledgeSource
from chess_chat.knowlege_source.list import ListKS

GREETING_RESPONSES = (
    "Hello! Ready to sharpen your chess skills?",
    "Greetings, Grandmaster in the making! How can I assist you today?",
    "Welcome back! Let's make your next move together.",
    "Hey there! Ready for another round of chess training?",
    "Good to see you! Let's checkmate some challenges today.",
    "Hello! Let me be your guide on the 64 squares today.",
    "Welcome! Ready to strategize?",
    "Hey! Let's make every move count today.",
    "Greetings! Dive into the world of chess with me.",
    "Hello, chess enthusiast! How can I elevate your game today?",
    "Welcome back! Let's pick up where we left off.",
    "Hey! Ready to tackle some chess puzzles?",
    "Good day! Let's set the board and begin our session.",
    "Hello! The chessboard awaits. How can I assist you?",
    "Welcome!. Let's master the art of chess together.",
    "Greetings! Ready to outsmart your opponents?",
    "Hey there! Let's focus on your endgame today.",
    "Hello! I'm here to help you dominate the board.",
    "Welcome! Let's explore some classic chess openings together.",
    "Hey! Ready to analyze some famous games?",
    "Good to see you! Let's work on your chess tactics.",
    "Hello! I'm excited to help you improve your strategy.",
    "Welcome back! Let's continue our journey to chess mastery.",
    "Greetings! Ready for some chess drills?",
    "Hey! Let's dive deep into the world of chess endgames.",
    "Hello! I'm here to guide you through the intricacies of chess.",
    "Welcome! Ready to challenge yourself with some chess puzzles?",
    "Hey there! Let's perfect your chess moves.",
    "Good day! I'm eager to help you refine your skills.",
    "Hello! Let's explore the beauty of chess together.",
    "Welcome back! I'm ready to assist you in your chess journey.",
    "Greetings! Ready to learn some new chess techniques?",
    "Hey! Let's work on strengthening your chess foundation.",
    "Hello! I'm here to help you navigate the chessboard.",
    "Welcome! Let's dive into some intense chess training sessions.",
    "Hey there! Ready to learn from the greats?",
    "Good to see you! Let's decode some famous chess matches.",
    "Hello! Ready to challenge me with your moves?",
    "Welcome! Let's embark on a new chess adventure today.",
    "Greetings! I'm here to help you master the game of kings.",
    "Hey! Ready to explore some advanced chess strategies?",
    "Hello! Let's make every chess move a masterpiece.",
    "Welcome back! I'm eager to see your progress.",
    "Hey there! Let's dive into the world of chess tactics.",
    "Good day! Ready to conquer the chessboard?",
    "Hello! Let's work on your chess vision and foresight.",
    "Welcome! Ready to achieve chess greatness?",
    "Greetings! Ready to face some challenging chess scenarios?",
    "Hey! Let's work together to elevate your chess game.",
    "Hello! The 64 squares await. Let's make some memorable moves."
)

class GreetingKS(ListKS):
    """
    Represents a knowledge source that provides responses for greeting messages.
    
    Inherits from the ListKS class and uses a predefined list of responses (`GREETING_RESPONSES`) 
    to generate suitable replies for messages containing greetings.
    
    Attributes:
    -----------
    RESPONSES : list[str]
        A predefined list of responses for greeting messages.
    """
    RESPONSES = GREETING_RESPONSES
    
    
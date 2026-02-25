from chess_chat.knowlege_source.list import ListKS


CURSING_RESPONSES =  (
    "I apologize for any inconvenience. How can I assist you further?",
    "I'm here to help. Please keep our conversation respectful.",
    "Sorry to hear you're feeling this way. How can I help?",
    "I understand your frustration. Let's find a solution together.",
    "Let's focus on the issue at hand. How can I assist you?",
    "I'm doing my best to help. Please provide more details about your concern.",
    "I'm sorry you're feeling this way. Can you tell me more about your issue?",
    "I'm here to assist. Let's keep our conversation productive.",
    "I strive to provide accurate information. Please let me know your concerns.",
    "Your feedback is important. Let's address your concerns.",
    "I'm sorry if I misunderstood earlier. Please clarify your request.",
    "I aim to be helpful. Please let me know how I can assist you better.",
    "I value our interaction. Let's keep it positive.",
    "I'm here to provide answers. Please let me know your questions.",
    "Let's work together to resolve your concerns.",
    "I'm doing my best. Please let me know how I can be of further assistance.",
    "I understand emotions can run high. How can I help you now?",
    "I'm here to guide you. Please share more about your issue.",
    "I'm always learning. Please let me know how I can improve.",
    "Your concerns are valid. Let's address them one by one.",
    "I appreciate your patience. How can I assist you further?",
    "Let's find a solution together. Please share more details.",
    "I'm here to make things easier for you. Let's discuss your concerns.",
    "I apologize for any confusion. Can you please rephrase your question?",
    "I'm committed to helping you. Please let me know your concerns.",
    "I value constructive feedback. Please share your thoughts.",
    "I'm here to listen. Please let me know your issues.",
    "I strive for clarity. Please let me know if there's any confusion.",
    "I'm always here to assist. Let's keep our conversation constructive.",
    "I understand that technology can be frustrating. Let's work through this together.",
    "I'm designed to be helpful. Please guide me to assist you better.",
    "I'm sorry for any oversight. Let's address your concerns.",
    "I'm here to provide support. Please let me know your questions.",
    "I appreciate your feedback. Let's find a way forward.",
    "I'm designed to assist. Please let me know how I can be of service.",
    "I'm here to make your experience better. Please share your concerns.",
    "I apologize if I didn't get it right the first time. Let's try again.",
    "I'm committed to your satisfaction. Please let me know how I can help.",
    "I'm here to provide answers. Let's address your concerns together.",
    "I understand your feelings. Please let me know how I can assist.",
    "I'm always here to help. Please share more about your issue.",
    "I strive to be accurate. Please let me know if there's any confusion.",
    "I'm designed to be user-friendly. Please guide me to assist you better.",
    "I apologize for any miscommunication. Let's resolve your concerns.",
    "I'm here to ensure a positive experience. Please share your feedback.",
    "I value our interaction. Please let me know how I can be of further service.",
    "I'm always learning. Your feedback helps me improve.",
    "I'm here to guide and assist. Please let me know your concerns.",
    "I understand the importance of clear communication. Let's address your questions.",
    "I'm committed to providing quality assistance. Please let me know how I can help."
)

class CursingKS(ListKS):
    """
    Represents a knowledge source that provides responses for cursing messages.
    
    Inherits from the ListKS class and uses a predefined list of responses (`CURSING_RESPONSES`) 
    to generate appropriate replies for messages containing curses or inappropriate language.
    
    Attributes:
    -----------
    RESPONSE_LIST : list[str]
        A predefined list of responses for cursing messages.
    """
    RESPONSES = CURSING_RESPONSES
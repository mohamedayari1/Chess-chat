from chess_chat.message.base import BaseMessage


class ChessMessage(BaseMessage):
    """
    Represents a message structure with additional chess-specific attributes, 
    suitable for a chess-related chat or messaging application.
    
    A `Message` inherits from `BaseMessage` and adds attributes to store 
    the Forsyth–Edwards Notation (FEN) and Portable Game Notation (PGN) representations 
    of a chess position, which are useful for communicating the state of a chess game 
    within a chat conversation.
    
    Attributes:
    -----------
    role : str
        Indicates the role of the message sender. Common roles include 'usser' and 'chatbot'
    
    content : str
        The actual text or content of the message. This is the main body of the message that carries the 
        information or data meant to be communicated.
    
    date : datetime
        The timestamp indicating when the message was created. Automatically set to the current date and 
        time when the message instance is created.
    
    fen : Optional[str]
        The Forsyth–Edwards Notation (FEN) representation of the chess position related to this message.
        If not applicable, this attribute is set to None.
        
    pgn : Optional[str]
        The Portable Game Notation (PGN) representation of the chess game related to this message.
        If not applicable, this attribute is set to None.
        
    in_response_to : Optional[Message]
        A reference to another Message instance that this message is responding to. This attribute allows
        for the construction of message chains or sequences, enabling the tracking of conversation history
        and context. If the message is not in response to any other, this attribute is set to None.
    
    Example:
    --------
    >>> chess_msg1 = Message(role='User', content='Let\'s play chess!', fen='startpos')
    >>> print(chess_msg1)
    role: User
    content: Let's play chess!
    date: 2023-09-22 12:34:56.789012
    fen: startpos
    pgn: None
    
    >>> chess_msg2 = Message(role='ChatBot', content='Sure, your move!', in_response_to=chess_msg1)
    >>> print(chess_msg2)
    role: Bot
    content: Sure, your move!
    date: 2023-09-22 12:35:56.789012
    fen: None
    pgn: None
    in_response_to: <Message instance>
    """
    def __init__(self, role: str, content: str, fen: str = None, pgn: str = None, in_response_to: 'Message' = None) -> None:
        super().__init__(role, content, in_response_to)
        self.fen = fen
        self.pgn = pgn
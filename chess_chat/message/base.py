from datetime import datetime
class BaseMessage:
    """
    Represents a basic message structure suitable for a chat or messaging application.

    A `BaseMessage` contains details about who sent the message (role), what the content of the message is, 
    and when it was sent. Additionally, it can be linked to other messages, allowing for the construction of 
    message chains or sequences.

    Attributes:
    -----------
    role : str
        Indicates the role of the message sender. Common roles include 'user' and 'chatbot.
        
    content : str
        The actual text or content of the message. This is the main body of the message that carries the 
        information or data meant to be communicated.
        
    date : datetime
        The timestamp indicating when the message was created. Automatically set to the current date and 
        time when the message instance is created.
    
    in_response_to : Optional[BaseMessage]
        A reference to another BaseMessage instance that this message is responding to. This attribute
        allows for the construction of message chains or sequences, enabling the tracking of conversation
        history and context. If the message is not in response to any other, this attribute is set to None.
    
    """
    def __init__(self,role:str,
                 content:str,
                 in_response_to:'BaseMessage') -> None:
        self.role = role
        self.content = content
        self.date = datetime.now()
        self.in_response_to = in_response_to
        

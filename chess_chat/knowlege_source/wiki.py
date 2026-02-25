from functools import cache
from typing import Iterable
from mediawikiapi import MediaWikiAPI, Config, WikipediaPage
import chess
from eco.lichess import book as OPENING_BOOK
import pandas as pd
import re
from chess_chat.knowlege_source.base import BaseKnowledgeSource

from chess_chat.message import MessageT
from chess_chat.message.chess import ChessMessage
WIKIBOOKS_API_URL = 'https://en.wikibooks.org/w/api.php'
LANGUAGE = 'en'
WIKI_BOOKS = MediaWikiAPI(config=Config(language=LANGUAGE,mediawiki_url=WIKIBOOKS_API_URL))

@cache
def find_page(title:str) -> WikipediaPage:
    return WIKI_BOOKS.page(title=title,auto_suggest=False)
    
def dataframe_to_chat_str(df: pd.DataFrame) -> str:
    """Converts a Pandas DataFrame into a chatbot-friendly string format."""
    
    table_str_list = []
    
    # Add headers (column names) first
    headers = " | ".join(df.columns)
    table_str_list.append(headers)
    table_str_list.append("-" * len(headers))  # A line to visually separate headers from rows
    
    for _, row in df.iterrows():
        row_str = " | ".join(row.dropna().map(str).tolist())
        table_str_list.append(row_str)
        
    return "\n".join(table_str_list)
class WikiPage:
    """
    Represents a Wikipedia page with methods to retrieve specific sections and tables.

    The class provides utility functions to interface with a WikipediaPage object,
    enabling users to extract specific sections, determine the presence of certain
    sections, retrieve tables, and more.
    
    Attributes:
    -----------
    wiki_page : WikipediaPage
        The underlying WikipediaPage object fetched using the MediaWikiAPI.
    """
    def __init__(self,wiki_page:WikipediaPage) -> None:
        """
        Initializes a new WikiPage instance.
        
        Parameters:
        -----------
        wiki_page : WikipediaPage
            The underlying WikipediaPage object fetched using the MediaWikiAPI.
        """
        self.wiki_page = wiki_page
        
    def is_section(self,section:str) -> bool:
        """
        Checks if the specified section exists in the Wikipedia page.

        Parameters:
        -----------
        section : str
            The name of the section to check for existence.

        Returns:
        --------
        bool
            True if the section exists, False otherwise.
        """
        return section in self.wiki_page.sections
    
    def section_idx(self,section:str) -> int:
        """
        Gets the index of the specified section in the Wikipedia page's section list.

        Parameters:
        -----------
        section : str
            The name of the section to get the index for.

        Returns:
        --------
        int
            The index of the section if found, -1 otherwise.
        """
        for i,s in enumerate(self.sections()):
            if s == section:
                return i
        return -1
    
    def tables(self) -> list[str]:
    
        
        """
        Retrieves all tables present in the Wikipedia page.

        Returns:
        --------
        list[str]
            A list of tables from the Wikipedia page converted to str.
    
        """
        if self.wiki_page:
            tables = pd.read_html(self.wiki_page.url)
            tabs = []
            for tab in tables:
                if tab.isna().sum().sum()< 0.2*tab.size and tab.shape[0] > 4:
                    tabs.append(tab)
            
            return [dataframe_to_chat_str(tab) for tab in tabs]
        return []
    
    def sections(self) -> list[str]:
        return self.wiki_page.sections[1:-2]
    
    def section(self,section:str)-> str:
        """
        Extracts the content of the specified section from the Wikipedia page.

        Parameters:
        -----------
        section : str
            The name of the section to retrieve the content for.

        Returns:
        --------
        str
            The content of the specified section, None if the section doesn't exist.
        """
        page = self.wiki_page
        if self.is_section(section):
            if section_content:= page.section(section):
                return section_content
            section_idx = self.section_idx(section)
            section_sep_regex = "\n=.*?=\n"
            sections = re.split(section_sep_regex,page.content)[1:]
            section_content = sections[section_idx]
            return section_content         
        return None
        
    

class WikiOpeningKS(BaseKnowledgeSource[ChessMessage],WikiPage):
    """
    Represents a knowledge source for chess openings using information from a Wikipedia page.
    
    Inherits from BaseKnowledgeSource tailored for ChessMessages and WikiPage to access Wikipedia 
    data.
    Action API
    API documentation
    Other APIs
    Code stewardship
    
    Attributes:
    -----------
    board : chess.Board
        The current chess board position.
    
    opening : dict
        Information about the current chess opening.
    """
    def __init__(self,board:chess.Board,opening:dict,wiki_page) -> None:
        """
        Initializes a new WikiOpeningKS instance.

        Parameters:
        -----------
        board : chess.Board
            The current state of the chess board.
        opening : dict
            Dictionary representing the current chess opening.
        wiki_page : WikipediaPage
            The Wikipedia page associated with the current chess opening.
        """
        super().__init__(wiki_page)
        self.board = board.copy()
        self.opening = opening
    
    
    

    @classmethod  
    def fetch(cls,message:ChessMessage)-> 'WikiOpeningKS':
        """
        Fetches the appropriate knowledge source based on the provided chess message.

        Parameters:
        -----------
        message : ChessMessage
            The message containing the FEN string of the current chess position.

        Returns:
        --------
        WikiOpeningKS
            An instance of the WikiOpeningKS class populated with the appropriate board state, opening, and wiki page.
        """
                
        def pgn2wiki(pgn:str)-> str:
            pgn = pgn.split(' ')
            title = "Chess Opening Theory"
            for i in  range(len(pgn)):
                if i%3 == 0:
                    title += "/"+pgn[i]
                elif i%3 == 1:
                    title += " "+pgn[i]
                else :
                    title += '/'+pgn[i-2]+'..'+pgn[i]
        
            return title
        
        if message.fen is not None:
            board = chess.Board(message.fen)
            if board.fen() == chess.STARTING_FEN:
                wiki_page = None
                opening = "Chess Starting Position of the board "
            elif opening := OPENING_BOOK.find_opening(board):
                condidate_page_title = pgn2wiki(opening['pgn'])
                try:
                    wiki_page = find_page(condidate_page_title)
                    
                except:
                    wiki_page = None
                    
            else:
                wiki_page = None
                opening = None
        else:
            wiki_page = None
            opening = None
            board = chess.Board()
            
        return cls(board,opening,wiki_page)
    
    def get_knowledge(self) -> dict:
        """
        Retrieves knowledge about the given chess opening from the associated Wikipedia page.

        Returns:
        --------
        dict
            A dictionary containing consolidated information related to the chess opening.
        """
        knowledge = {}
        # Add opening name and moves if they exist
        knowledge["opening"] = self.opening
    
        # Fetch the sections from the Wikipedia page (or any other section you want)
        if self.wiki_page:
            for section in self.sections(): # verify indexes again
                knowledge[section] = self.section(section)
                
            # Retrieve tables from the Wikipedia page
            tables = self.tables()
            if tables:
                knowledge["tables"] = tables
        
        
        
        return knowledge
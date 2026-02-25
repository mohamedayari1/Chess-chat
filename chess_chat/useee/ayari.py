# Step 1: Import the necessary libraries and classes

from typing import Any
from chess import Board
from chess_chat.message.chess import ChessMessage
#from wiki import WikiOpeningKS
from chess_chat.knowlege_source.wiki import WikiOpeningKS

class NotOpeningValidFen(Exception):
    ...

# Step 2: Provide the correct FEN for the Spanish Opening
spanish_opening_fen = "r1bqkbnr/pppp1ppp/2n5/1B2p3/4P3/5N2/PPPP1PPP/RNBQK2R"
french_opening_fen =  "nbqk2r/ppp1Nppp/2n5/3p4/2P5/5N2/PPPP1PPP/RNBQK2R b KQkq - 0 1"

opening_fen_dic = {
    "spanish_opening_fen": spanish_opening_fen,
    "ponziani_opening_fen": "r1bqkbnr/pppp1ppp/2n5/4p3/4P3/2P2N2/PP1P1PPP/RNBQKB1R b KQkq - 0 3",
    "spanish_opening_fen": spanish_opening_fen,
    "2...Nc6 - King's Knight Opening": "r1bqkbnr/pppp1ppp/2n5/4p3/4P3/5N2/PPPP1PPP/RNBQKB1R w KQkq - 2 3",

}

def retreive_knowledge(message: str) -> dict[str,dict[str,Any]]:
    # Step 5: Create an instance of the WikiOpeningKS class
    opening_instance = WikiOpeningKS.fetch(message)

    # Step 6: Retrieve knowledge about the Spanish Opening
    opening_knowledge = opening_instance.get_knowledge()

    # Print the obtained knowledge
    return opening_knowledge


for opening_name in opening_fen_dic:

    # Step 3: Create a ChessMessage instance with the FEN
    fake_message = ChessMessage(role="bot",content="any text",pgn=None, fen=opening_fen_dic[opening_name])
    retreive_knowledge(fake_message)
    print(retreive_knowledge(fake_message).keys())
    break


SPANICH_OPENING_FEN = "r1bqkb1r/pppp1ppp/2n2n2/1B2p3/4P3/5N2/PPPP1PPP/RNBQK2R w KQkq - 2 5"
BUDAPEST_DEFENCE_PGN = "1. d4 Nf6 2. c4 e5 3. dxe5 Ng4"
fake_message = ChessMessage(role="bot",content="any text",pgn=None, fen=SPANICH_OPENING_FEN)



# from eco.lichess import book

# board = Board("rnbqk2r/pppp1ppp/2n5/1B2p3/4P3/5N2/PPPP1PPP/RNBQK2R b KQkq - 0 1")
# print(board)
# opening_name =book.get_opening_name(board)
# print(opening_name)
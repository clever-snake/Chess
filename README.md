# Chess

A chess game written from scratch in Python with [pygame](https://www.pygame.org/), where you play white against an AI opponent. The AI uses minimax search with alpha-beta pruning.

I built this to practice Python and game programming, and as a stepping stone towards a machine-learning-based evaluation function (see [Roadmap](#roadmap)). The rules engine and the AI are all my own code; only the piece images come from an external source (see [Credits](#credits)).

![Chess board](screenshots/board.png)

## Features

- Full piece movement for all six piece types
- Legal-move validation: you cannot make a move that leaves your own king in check
- Check, checkmate and stalemate detection
- Pawn promotion (always to a queen)
- Click to select a piece, with highlighted selected square and legal moves
- Board coordinates (A-H, 1-8)
- 10-minute chess clock per player, with a loss on time
- AI opponent (black): minimax search with alpha-beta pruning and a material-based evaluation

## Getting started

Requires Python 3.9+.

```bash
git clone https://github.com/clever-snake/Chess.git
cd Chess
python3 -m venv venv
source venv/bin/activate        # on Windows: venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

## How to play

You play white. Click a piece to select it, then click one of the highlighted squares to move. The bot answers as black. Bot thinking time is deducted from its own clock, and its time per move is printed in the terminal.

## How the AI works

1. **Move generation.** For each piece, pseudo-legal moves are generated (sliding directions for rook/bishop/queen, offsets for knight/king, special rules for pawns). A move is legal only if, after playing it on a copy of the board, the mover's king is not in check.
2. **Evaluation.** A position is scored by material: pawn 1, knight 3, bishop 3, rook 5, queen 9. Positive scores favour white, negative favour black.
3. **Minimax.** The search looks a fixed number of moves ahead (3 by default). White tries to maximise the score and black tries to minimise it, and a checkmate counts as a score of ±1000.
4. **Alpha-beta pruning.** Branches that cannot change the final decision are skipped, which makes deeper searches affordable without changing the result.

The search depth is set in `main.py` (the `best_move(board, 3, turn)` call), and the clock length by `START_TIME`.

## Project structure

```
main.py            pygame window, drawing, input, game flow, clock
board.py           board representation, move generation, rules, evaluation, minimax
images/            piece images (PNG)
screenshots/       screenshots used in this README
requirements.txt   dependencies
```

The board is a list of 8 lists. Squares are `None` or a two-character string such as `"wP"` (white pawn) or `"bK"` (black king).

## Roadmap

- [ ] Castling and en passant
- [ ] Draws by repetition, insufficient material and the 50-move rule
- [ ] Move ordering (captures first) and a faster board copy, so the AI can search deeper
- [ ] Run the AI without freezing the window while it thinks
- [ ] Display of the last moves
- [ ] Machine-learning evaluation function (trained on evaluated positions from Lichess) and a comparison against the material-based bot

## Credits

Piece images: the *cburnett* set by [Colin M.L. Burnett](https://en.wikipedia.org/wiki/User:Cburnett), as distributed with [Lichess](https://github.com/lichess-org/lila) under the [GPLv2+](https://www.gnu.org/licenses/gpl-2.0.txt) license. They were converted from SVG to 80x80 PNG.

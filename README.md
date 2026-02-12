# Block World Agent

A Python agent that solves Block World puzzles optimally using A* search algorithm.

## What is the Block World Puzzle?

The Block World puzzle is a classic problem-solving challenge where you have:
- **Blocks** labeled with letters (A, B, C, etc.)
- **Stacks** of blocks arranged on a table
- **Goal** to rearrange the blocks into a target configuration

### The Rules

1. You can only move **one block at a time**
2. You can only move a block if **nothing is on top of it**
3. You can place a block either:
   - On top of another block
   - On the table (creating a new stack)

### Example

**Initial State:**
```
    C       E
    B       D
    A
-----------------
    Table
```

**Goal State:**
```
    C
    A       B
            E
            D
-----------------
    Table
```

**Solution:**
1. Move C to Table
2. Move B to E
3. Move C to A

## What Does This Agent Do?

This agent automatically finds the **shortest possible sequence of moves** to transform any initial block arrangement into a goal arrangement.

### Key Features

- ✅ **Optimal Solutions**: Always finds the minimum number of moves needed
- ✅ **Fast Performance**: Solves puzzles with up to 10 blocks in under a second
- ✅ **Smart Search**: Uses A* algorithm with heuristic guidance to explore efficiently
- ✅ **Complete**: Guaranteed to find a solution if one exists

## How to Use

### Running the Agent

1. Make sure you have Python installed
2. Run the test file:
```bash
python main.py
```



### Input Format

Arrangements are represented as **lists of lists**:
- Each inner list is a stack of blocks
- First element is on the table, last element is on top
- Example: `[["A", "B"], ["C"]]` means:
  - Stack 1: A on table, B on top of A
  - Stack 2: C on table

### Output Format

The agent returns a **list of moves**:
- Each move is a tuple: `(block_to_move, destination)`
- Destination is either another block or `"Table"`
- Example: `[("C", "Table"), ("B", "E"), ("C", "A")]`

## How It Works

The agent uses **A* search** with a smart heuristic:

1. **Explores states systematically** - considers all possible moves
2. **Prioritizes promising paths** - uses a heuristic to estimate remaining moves
3. **Avoids revisiting states** - tracks explored configurations
4. **Finds optimal solution** - guarantees shortest path

### The Heuristic

The agent counts how many blocks are **not on their correct supporting block**. This helps guide the search toward the goal efficiently.

## Performance

| Number of Blocks | Typical Solve Time |
|-----------------|-------------------|
| 5 blocks | < 0.01 seconds |
| 9 blocks | 0.1 - 0.3 seconds |
| 15 blocks | 1 - 5 seconds |
| 20+ blocks | May be slow |

## Files

- `BlockWorldAgent.py` - The main agent implementation
- `main.py` - Test cases demonstrating the agent
- `README.md` - This file

## Example Test Cases

The agent successfully solves various challenges:
- Simple rearrangements (3 moves)
- Building single tall stacks (3 moves)
- Reversing block order (5 moves)
- Complex multi-stack rearrangements (10+ moves)

## Limitations

- Performance degrades with 20+ blocks due to exponential state space growth
- Does not learn or improve from solving multiple puzzles
- Assumes all blocks and goal states are valid

## Future Improvements

Potential enhancements could include:
- More sophisticated heuristics for larger problems
- Parallel processing for faster exploration
- Learning-based approaches to recognize patterns

---

**Algorithm**: A* Search with Misplaced Blocks Heuristic

# 🥋 drill-dojo

Keep your programming sharp with spaced-repetition coding drills, right in your terminal.

Each exercise is a flash card. `/drill` opens a blank function in nano, with no
autocomplete and no peeking, and you write it from memory. The tests grade it the
moment you exit, and the result decides when you'll see that card again. You'll
see cards you nail less and less often, and cards you struggle with come back fast.

On top of that: XP, belt ranks from white to black (then dan stripes), daily
streaks, trophies, and a stats pane with a GitHub-style heatmap and a skill tree.

**152 exercises** across 31 lessons, from easy to friendly medium. No LeetCode hards.

| Track | Lessons |
| --- | --- |
| Python syntax | list comprehensions, dicts, sets & tuples, strings & slicing, sorting & lambdas, built-ins, generators, classes |
| DSA patterns | hash maps, two pointers, sliding window, stacks & queues, binary search, recursion, linked lists |
| Trees & graphs | tree DFS/BFS, graph DFS/BFS, grids, heaps (incl. Dijkstra), backtracking, dynamic programming |
| PyTorch | tensors & broadcasting, softmax & losses, LayerNorm/RMSNorm/SwiGLU, attention & GQA, RoPE, KV cache & top-k/top-p decoding, `torch.compile` & Dynamo (backends, graph breaks, dynamic shapes), FX passes & custom autograd |

## Install

1. Clone the lessons somewhere you'll keep them:

   ```sh
   git clone https://github.com/jlonge4/drill-dojo.git ~/drill-dojo
   ```

2. Install the Claude Code plugin. At the prompt of a terminal session:

   ```
   /plugin install drill-dojo --marketplace jlonge4/drill-dojo
   ```

   Answer `y` to add the marketplace, then pick a scope. From a shell, use this instead:
   `claude plugin install drill-dojo --marketplace jlonge4/drill-dojo`.

3. Set its options when asked, or later in `/config`, under drill-dojo:
   - **lessons_dir**: the absolute path to the clone's `dsa` folder, e.g. `/Users/you/drill-dojo/dsa`
   - **python**: `python3` is fine for the DSA lessons. For PyTorch mode, use a Python with
     `torch` installed, e.g. a venv's `bin/python`.
   - **editor**: on macOS, run `brew install nano` and set `/opt/homebrew/bin/nano`. The `nano`
     that ships with macOS is really pico, which types tab characters into your Python.

## Use

```
/drill            next card: due reviews first, then new cards in lesson order
/drill torch      PyTorch mode
/drill random     a random lesson (due reviews still come first)
/drill 09         a card from lesson 09 (or t04, or a function name like two_sum)
/drill giveup     see a solution (the card comes back tomorrow)
/drill skip       put the current card down (snoozed for today)
/drill stats      the dojo pane: belt, streak, recall rate, heatmap, skill tree, trophies
```

In nano, **ctrl+X saves and grades**. Exit without changing anything to back out (that card is snoozed for the day).
If a drill fails, your code is kept for the next try, and you can ask Claude for a hint.

## How cards come back

A small version of the SM-2 algorithm Anki uses:

- **First try:** the gap grows, roughly 1, 3, 8, then 20 days and beyond.
- **Passed after retries:** a shorter gap.
- **Gave up:** tomorrow.
- **Mastered:** a card counts as mastered once its gap reaches 21 days.

Your progress lives in `dsa/.drill/progress.json`, which git ignores.

## Without Claude Code

Every lesson is a plain Python file. Fill in the stubs and run it to see ✅/❌ for each exercise.
`python dsa/progress.py` shows how far along you are.
`python dsa/drill.py` (or `drill.py torch`, `drill.py 09`) runs the same drills in any terminal.

Tests need Python 3.10+. The PyTorch lessons need `torch`, tested with 2.16.

## License

MIT

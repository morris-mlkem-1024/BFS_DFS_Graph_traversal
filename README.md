# Graph Traversal: BFS and DFS

## Algorithm 1: Breadth-First Search (BFS)

1. Start with a graph G, a starting node `start`, an empty Queue `Q`, and an empty Visited set `V`.
2. Mark `start` as visited (add `start` to `V`) and enqueue `start` into `Q`.
3. While `Q` is not empty:
   - Dequeue the front node from `Q` and call it `current`.
   - Process/Print `current`.
   - For each neighbor `N` of `current` (in alphabetical/numerical order):
     - If `N` is not in `V`:
       - Mark `N` as visited (add `N` to `V`).
       - Enqueue `N` into `Q`.
4. End when `Q` is empty.

## Algorithm 2: Depth-First Search (DFS — Iterative with Stack)

1. Start with a graph G, a starting node `start`, an empty Stack `S`, and an empty Visited set `V`.
2. Push `start` onto `S`.
3. While `S` is not empty:
   - Pop the top node from `S` and call it `current`.
   - If `current` is not in `V`:
     - Mark `current` as visited (add `current` to `V`).
     - Process/Print `current`.
     - For each neighbor `N` of `current` (pushed in reverse order so the first alphabetical neighbor is on top):
       - If `N` is not in `V`:
         - Push `N` onto `S`.
4. End when `S` is empty.

## Algorithm 3: Depth-First Search (DFS — Recursive)

1. **Start** with a graph `G`, a current node `current`, and a Visited set `V` (initialized as empty on the first call).
2. **Mark** `current` as visited (add `current` to `V`).
3. **Process/Print** `current`.
4. **For each** neighbor `N` of `current` (in alphabetical/numerical order):
   - **If** `N` is not in `V`:
     - **Recursively call** `DFS(G, N, V)`.
5. **End** when all reachable neighbors have been visited and the recursion unwinds.

---
id: javadfs
title: Depth-First Search (DFS) Using Java
sidebar_label: Depth-First Search (DFS) Using Java
description: "In this blog post, we'll explore Depth-First Search (DFS) using Java, a graph traversal algorithm used to explore vertices and edges by going as deep as possible before backtracking."
tags: [dsa, algorithms, graph, traversal]
---

### Definition:

Depth-First Search (DFS) is a graph traversal algorithm used to explore vertices and edges in a depthward motion, meaning it goes as deep as possible into a graph before backtracking. DFS starts from a source node and follows paths until there are no unvisited nodes left in that path. Once it reaches a dead-end (i.e., no more unvisited neighbors), it backtracks to explore other paths. It is widely applied in graph-related problems like pathfinding, cycle detection, and solving mazes.

### Video Explanation

<LiteYouTubeEmbed
  id="Qzf1a--rhp8"
  params="autoplay=1&autohide=1&showinfo=0&rel=0"
  title="G-6. Depth-First Search (DFS) | C++ and Java | Traversal Technique in Graphs"
  lazyLoad={true}
  webp
/>

### Characteristics:

- **Recursive or Stack-Based Traversal**:
  - DFS can be implemented recursively using a function call stack or iteratively using an explicit stack. At each node, it marks the node as visited and explores all its unvisited neighbors before backtracking.

- **Preorder Traversal**:
  - DFS visits a node before its neighbors, which can resemble preorder traversal in trees. This makes it useful in applications such as topological sorting or checking the existence of cycles in directed graphs.

- **Backtracking**:
  - DFS naturally involves backtracking. After fully exploring all paths from the current node, DFS backtracks to previously visited nodes to explore any remaining unvisited neighbors.

### Time Complexity:

- **Best, Average, and Worst Case: $O(V + E)$**
Here, V represents the number of vertices, and E represents the number of edges. The algorithm visits each vertex and edge exactly once in the worst-case scenario.

### Space Complexity:

- **Space Complexity: $O(V)$**  
  In the worst case, DFS may use space proportional to the number of vertices due to either the recursion stack or an explicit stack used during traversal.

### Java Implementation:

```java
import java.util.*;

public class DepthFirstSearch {
    
    // Function to perform DFS traversal
    public static void dfs(int node, List<List<Integer>> adjList, boolean[] visited) {
        visited[node] = true;
        System.out.print(node + " ");

        for (int neighbor : adjList.get(node)) {
            if (!visited[neighbor]) {
                dfs(neighbor, adjList, visited);
            }
        }
    }

    public static void main(String[] args) {
        int n = 5;  // number of nodes
        List<List<Integer>> adjList = new ArrayList<>();
        for (int i = 0; i < n; i++) {
            adjList.add(new ArrayList<>());
        }

        // Adding edges to the adjacency list
        adjList.get(0).add(1);
        adjList.get(0).add(2);
        adjList.get(1).add(0);
        adjList.get(1).add(3);
        adjList.get(1).add(4);
        adjList.get(2).add(0);
        adjList.get(3).add(1);
        adjList.get(4).add(1);

        // Mark all vertices as unvisited
        boolean[] visited = new boolean[n];
        int startNode = 0;
        
        System.out.println("DFS traversal starting from node " + startNode + ": ");
        dfs(startNode, adjList, visited);
        System.out.println();
    }
}

```
### Output

Running `DepthFirstSearch` prints:

```text
DFS traversal starting from node 0: 
0 1 3 4 2 
```

The graph has edges `0-1`, `0-2`, `1-3` and `1-4`, stored in both directions. Starting at `0`, DFS goes to the first neighbour `1`, then all the way down to `1`'s unvisited neighbours `3` and `4`, and only then backtracks to `0` to visit `2`. A breadth-first search would print `0 1 2 3 4`. The fact that `2` comes **last** is what makes this depth-first.

### Regression Test

The test below calls the `dfs` method above, captures what it prints, and compares it with the expected order. It covers the article's example and three boundary cases:

- a **single node**;
- a **disconnected** graph, where nodes not reachable from the start must not be printed;
- a **triangle** `0-1-2-0`, where the cycle must not make DFS loop forever.

The test exits with status `1` if any case fails.

```java
import java.io.ByteArrayOutputStream;
import java.io.PrintStream;
import java.util.*;

public class DepthFirstSearchTest {

    static List<List<Integer>> graph(int n, int[][] edges) {
        List<List<Integer>> adj = new ArrayList<>();
        for (int i = 0; i < n; i++) adj.add(new ArrayList<>());
        for (int[] e : edges) {           // undirected: store both directions
            adj.get(e[0]).add(e[1]);
            adj.get(e[1]).add(e[0]);
        }
        return adj;
    }

    static String run(int n, int[][] edges, int start) {
        PrintStream original = System.out;
        ByteArrayOutputStream buffer = new ByteArrayOutputStream();
        System.setOut(new PrintStream(buffer));
        String result;
        try {
            DepthFirstSearch.dfs(start, graph(n, edges), new boolean[n]);
            System.out.flush();
            result = buffer.toString().trim();
        } catch (StackOverflowError e) {
            result = "StackOverflowError";   // DFS never terminated
        } finally {
            System.setOut(original);
        }
        return result;
    }

    static int failures = 0;

    static void check(String name, String actual, String expected) {
        boolean ok = actual.equals(expected);
        if (!ok) failures++;
        System.out.println((ok ? "PASS " : "FAIL ") + name + ": expected [" + expected + "] got [" + actual + "]");
    }

    public static void main(String[] args) {
        check("article example", run(5, new int[][]{{0, 1}, {0, 2}, {1, 3}, {1, 4}}, 0), "0 1 3 4 2");
        check("single node", run(1, new int[][]{}, 0), "0");
        check("disconnected", run(4, new int[][]{{0, 1}}, 0), "0 1");
        check("triangle cycle", run(3, new int[][]{{0, 1}, {1, 2}, {2, 0}}, 0), "0 1 2");
        System.out.println(failures == 0 ? "ALL PASSED" : failures + " FAILED");
        System.exit(failures == 0 ? 0 : 1);
    }
}
```

Expected test output:

```text
PASS article example: expected [0 1 3 4 2] got [0 1 3 4 2]
PASS single node: expected [0] got [0]
PASS disconnected: expected [0 1] got [0 1]
PASS triangle cycle: expected [0 1 2] got [0 1 2]
ALL PASSED
```

**Why the test matters, shown with a mutant.** Delete one line from `dfs`, `visited[node] = true;`, and run the test again. Every edge is stored in both directions, so DFS goes `0 → 1 → 0 → 1 → ...` forever, until the call stack overflows. Even the single-node case still passes, because node `0` has no neighbours, but the article example, the disconnected graph and the triangle all fail with `StackOverflowError`. The `visited` array is what stops DFS from revisiting a node, and this test catches anyone who removes it. (The mutant is only for demonstration. The code above keeps the line.)

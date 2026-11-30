---
id: graph-reversal 
title: Graph-reversal
sidebar_label: Graph-reversal 
description: "Reverse a directed graph so that the incoming edges will be converted to outgoing edges betwwen the same nodes."  
tags: [dsa, algorithms, graph]
---

### Problem Statement:
Suppose we have a directed graph, we have to find its reverse so if an edge goes from i to j, it now goes from j to i. Here input will be an adjacency list, and if there are n nodes, the nodes will be (0, 1, ..., n-1).

<AdsComponent />

### Approach:
The approach to transposing a directed graph involves creating a new structure to hold reversed edges. For each vertex, the algorithm iterates through its outgoing edges and appends the vertex to the list of the target vertex in the new structure. This efficiently constructs the transposed graph in linear time relative to the number of vertices and edges.

### Algorithm Steps:

1. **Initialize Result Structure**:
   - Create a list (or vector) `ans` of empty lists, with a size equal to the number of vertices in the graph.

2. **Iterate Over Each Vertex**:
   - For each vertex `i` in the graph:
     - Retrieve the list of vertices that `i` points to (i.e., its outgoing edges).

3. **Reverse Edges**:
   - For each vertex `x` in the outgoing edges of vertex `i`:
     - Append vertex `i` to the list at index `x` in `ans`. This step captures the transposition of the edge from `x` to `i`.

4. **Return Transposed Graph**:
   - Return the `ans` list, which now represents the transposed graph.

These steps succinctly outline the algorithm's approach to transforming the directed graph into its transpose.
### Time Complexity:
- The time complexity of the program is `O(V + E)`, where `V` is the number of vertices and `E` is the number of edges, as it processes each vertex and edge once.

### Sample Input:

```
    {{1, 2}, {4}, {4}, {1, 2}, {3}}
```
### Sample Output:

```
    [[], [0, 3], [0, 3], [4], [1, 2]]
```

<AdsComponent />

### Explanation of Sample:

- The input `graph = [[1,2],[4],[4],[1,2],[3]]` represents a directed graph as an adjacency list where:
  
    - Node 0 points to nodes 1 and 2.
    - Node 1 points to node 4.
    - Node 2 points to node 4.
    - Node 3 points to nodes 1 and 2.
    - Node 4 points to node 3.

- The reversed graph representation is `ans = [[], [0, 3], [0, 3], [4], [1, 2]]`, which means:
  
    - Node 0 has no outgoing edges.
    - Nodes 1 and 2 have outgoing edges to nodes 0 and 3.
    - Node 3 has an outgoing edge to node 4.
    - Node 4 has outgoing edges to nodes 1 and 2.

### Tracing the Intermediate States:

The core operation `reversed[destination].push_back(source)` flips each directed edge `source -> destination` into `destination -> source`:

- **Pre-allocation**: `ans` is initialized to `graph.size()` empty lists (`[[], [], [], [], []]`) before iterating, because a destination vertex `x` can appear in `graph[i]` before `i` reaches `x` (for example, `i = 0` inserts into `ans[1]` and `ans[2]`), and nodes with zero in-degree (such as node `0`) must remain as `[]`.
- **Ascending order**: Because `source` iterates from `0` to `n - 1`, incoming neighbors in each `ans[destination]` are appended in ascending order.

For the worked example `graph = {{1, 2}, {4}, {4}, {1, 2}, {3}}`, `ans` evolves as follows:

- Initialized (`n = 5`): `[[], [], [], [], []]`
- After `source = 0` (`graph[0] = {1, 2}`): `[[], [0], [0], [], []]`
- After `source = 1` (`graph[1] = {4}`): `[[], [0], [0], [], [1]]`
- After `source = 2` (`graph[2] = {4}`): `[[], [0], [0], [], [1, 2]]`
- After `source = 3` (`graph[3] = {1, 2}`): `[[], [0, 3], [0, 3], [], [1, 2]]`
- After `source = 4` (`graph[4] = {3}`): `[[], [0, 3], [0, 3], [4], [1, 2]]`

### Boundary Example:

Consistent with the contract (`n` nodes labeled `0, 1, ..., n - 1`), consider a minimal graph with `n = 1` isolated node and no edges:

- **Input**: `{{}}` (represented as `[[]]`)
- **Expected Output**: `[[]]`
- **Trace**: `ans` is initialized to `[[]]` (`size = 1`). Since `graph[0]` is empty, the inner loop executes zero times and `ans` remains `[[]]`.

### Diagrammatic Representation of the input:
![directed_graph](https://github.com/user-attachments/assets/b3a8fc46-e508-45a0-bf97-458c2054f085)

### Diagrammatic Representation of the output:
![directed_graph1](https://github.com/user-attachments/assets/7cb03236-3f1a-49cc-b2ce-6ef73aac7fa4)

<AdsComponent />

### C++ Implementation:

```cpp
#include <iostream>
#include <ostream>
#include <sstream>
#include <string>
#include <vector>

using namespace std;

string formatAdjacencyList(const vector<vector<int>>& adj) {
    ostringstream out;
    out << "[";
    for (size_t i = 0; i < adj.size(); ++i) {
        if (i > 0) out << ", ";
        out << "[";
        for (size_t j = 0; j < adj[i].size(); ++j) {
            if (j > 0) out << ", ";
            out << adj[i][j];
        }
        out << "]";
    }
    out << "]";
    return out.str();
}

class Solution {
private:
    // Flip one directed edge (source -> destination) into (destination -> source).
    // Requires `reversed` to be pre-sized to `graph.size()` so `reversed[destination]`
    // already exists before vertex `destination` is visited in the outer loop.
    static void reverseEdge(vector<vector<int>>& reversed, int source, int destination) {
        reversed[destination].push_back(source);
    }

public:
    vector<vector<int>> solve(vector<vector<int>>& graph, ostream* traceOut = nullptr) {
        vector<vector<int>> ans(graph.size());
        if (traceOut != nullptr) {
            *traceOut << "Initial ans: " << formatAdjacencyList(ans) << "\n";
        }

        // Iterating `source` from 0 to n - 1 appends reversed neighbors in ascending order.
        for (size_t source = 0; source < graph.size(); ++source) {
            for (int destination : graph[source]) {
                reverseEdge(ans, static_cast<int>(source), destination);
            }
            if (traceOut != nullptr) {
                *traceOut << "After source " << source << ": "
                          << formatAdjacencyList(ans) << "\n";
            }
        }
        return ans;
    }
};

int main() {
    Solution ob;

    // 1. Worked example from the article
    vector<vector<int>> graph = {{1, 2}, {4}, {4}, {1, 2}, {3}};
    cout << "Worked example input: " << formatAdjacencyList(graph) << "\n";
    vector<vector<int>> result = ob.solve(graph, &cout);
    cout << "Worked example output: " << formatAdjacencyList(result) << "\n";

    // 2. Boundary example: 1 isolated node (0 edges)
    vector<vector<int>> boundaryGraph = {{}};
    cout << "Boundary example input: " << formatAdjacencyList(boundaryGraph) << "\n";
    vector<vector<int>> boundaryResult = ob.solve(boundaryGraph);
    cout << "Boundary example output: " << formatAdjacencyList(boundaryResult) << "\n";

    return 0;
}
```

#### Expected Program Output:

```text
Worked example input: [[1, 2], [4], [4], [1, 2], [3]]
Initial ans: [[], [], [], [], []]
After source 0: [[], [0], [0], [], []]
After source 1: [[], [0], [0], [], [1]]
After source 2: [[], [0], [0], [], [1, 2]]
After source 3: [[], [0, 3], [0, 3], [], [1, 2]]
After source 4: [[], [0, 3], [0, 3], [4], [1, 2]]
Worked example output: [[], [0, 3], [0, 3], [4], [1, 2]]
Boundary example input: [[]]
Boundary example output: [[]]
```

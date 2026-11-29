---

id: priority-scheduling
title: Priority Scheduling Algorithm
sidebar_label: "Priority Scheduling"
sidebar_position: 7
description: Priority Scheduling is a scheduling algorithm that selects processes based on priority. Higher priority processes are executed before lower priority ones.
tags: [Scheduling, Priority]

---

# Priority Scheduling Algorithm

## Introduction

The **Priority Scheduling** algorithm is a process scheduling technique where processes are assigned priorities. In this implementation, a lower numerical priority value means a higher priority. The input tuple is `(process_id, burst_time, priority)` and has no arrival-time field.

### Example

Consider four processes with the following burst times and priorities:
- Process 1: `10 units` (Priority 2)
- Process 2: `1 unit` (Priority 1)
- Process 3: `2 units` (Priority 3)
- Process 4: `1 unit` (Priority 4)

The implementation sorts by `(priority, process_id)`, so these processes execute in the order Process 2, Process 1, Process 3, then Process 4. All listed processes are treated as ready at the start; this example does not model arrival times.

## Video Explanation 

<LiteYouTubeEmbed
  id="rsDGfFxSgiY"
  params="autoplay=1&autohide=1&showinfo=0&rel=0"
  title="L-2.8: Pre-emptive Priority Scheduling Algorithm with Example | Operating System"
  lazyLoad={true}
  webp
/>

## Problem Definition

Given a list of processes along with their burst times and priorities, calculate the waiting times, turnaround times, average waiting time, and average turnaround time for the processes.

### Key Concepts

- **Waiting Time**: The amount of time a process spends waiting before it starts executing.
- **Turnaround Time**: In this implementation, the time from the start of scheduling until a process completes, calculated as its waiting time plus its burst time. Arrival times are not represented.

## Priority Scheduling Approach

In this non-preemptive implementation, all processes are sorted once before the waiting times are calculated:
- A lower numerical priority value sorts first and represents higher priority.
- When priorities are equal, the lower process ID sorts first because the key is `(priority, process_id)`.
- This tie-break is based on process ID, not arrival order. The tuples contain no arrival-time field.
- Waiting times assume every process is available before execution begins.

## Code Implementation in Python

Below is the Python implementation for the Priority Scheduling algorithm:

```python
from typing import List, Tuple

def calculate_wait_times(processes: List[Tuple[int, int, int]]) -> List[int]:
    """
    Calculate the waiting times for a list of processes given their burst times and priorities.
    """
    # Sort by priority (lower number is higher priority), then by process ID.
    processes.sort(key=lambda x: (x[2], x[0]))
    n = len(processes)
    wait_times = [0] * n
    
    for i in range(1, n):
        wait_times[i] = processes[i - 1][1] + wait_times[i - 1]
    
    return wait_times

def calculate_turnaround_times(processes: List[Tuple[int, int, int]], wait_times: List[int]) -> List[int]:
    """
    Calculate the turnaround times for a list of processes.
    Turnaround time is the sum of waiting time and burst time for each process.
    """
    return [processes[i][1] + wait_times[i] for i in range(len(processes))]

def calculate_avg_turnaround_time(turnaround_times: List[int]) -> float:
    """
    Calculate the average turnaround time for a list of processes.
    """
    return sum(turnaround_times) / len(turnaround_times)

def calculate_avg_wait_time(wait_times: List[int]) -> float:
    """
    Calculate the average waiting time for a list of processes.
    """
    return sum(wait_times) / len(wait_times)

if __name__ == "__main__":
    examples = {
        "original": [(1, 10, 2), (2, 1, 1), (3, 2, 3), (4, 1, 4)],
        "boundary": [(1, 5, 2)],
        "tie": [(9, 1, 2), (3, 2, 2)],
    }

    for name, processes in examples.items():
        wait_times = calculate_wait_times(processes)
        turnaround_times = calculate_turnaround_times(processes, wait_times)
        avg_wait_time = calculate_avg_wait_time(wait_times)
        avg_turnaround_time = calculate_avg_turnaround_time(turnaround_times)
        order = [process[0] for process in processes]

        print(f"{name} execution order = {order}")
        print(f"{name} waiting times = {wait_times}")
        print(f"{name} turnaround times = {turnaround_times}")
        print(f"{name} average waiting time = {avg_wait_time}")
        print(f"{name} average turnaround time = {avg_turnaround_time}")

```

## Explanation of the Code
- **Waiting time**:
  - Processes are sorted by priority and then by process ID; the tuples contain no arrival times.
  - The first sorted process has waiting time 0. Each later process waits for the sum of the burst times before it.
- **Turnaround time**: The waiting time plus the burst time.
- **Average times**: Each average divides the sum of its input list by that list's length, so the average functions require a non-empty list. The scheduling example uses one process as its smallest non-empty input; an empty-input policy is not defined here.

## Example Output
For the input where processes are [(1, 10, 2), (2, 1, 1), (3, 2, 3), (4, 1, 4)], the output is as follows:
```plaintext
Process ID    Burst Time    Priority    Waiting Time    Turnaround Time
2             1             1           0               1
1             10            2           1               11
3             2             3           11              13
4             1             4           13              14

Average waiting time = 6.25
Average turnaround time = 9.75
```

## Smallest Valid Input

A single process is the smallest non-empty input for this example:

```python
[(1, 5, 2)]
```

It is the only process after sorting, so it starts immediately and has waiting time `[0]`. Its turnaround time is `[5]`. The average waiting time is `0.0`, and the average turnaround time is `5.0`.

The average functions divide by the length of the list they receive. Their input list must therefore be non-empty. This precondition applies to each average function; this article does not define a general invalid-input policy.

The executed boundary results are:

```text
boundary execution order = [1]
boundary waiting times = [0]
boundary turnaround times = [5]
boundary average waiting time = 0.0
boundary average turnaround time = 5.0
```

## Equal-Priority Tie-Break

For `[(9, 1, 2), (3, 2, 2)]`, both priorities are 2. Sorting by `(priority, process_id)` puts process 3 first despite it appearing second in the input. Thus the tie is resolved by process ID, not arrival order. The execution results are:

```text
tie execution order = [3, 9]
tie waiting times = [0, 2]
tie turnaround times = [2, 3]
tie average waiting time = 1.0
tie average turnaround time = 2.5
```

## Time and Space Complexity
- **Time Complexity**: The time complexity is O(n log n) due to the sorting of processes, where n is the number of processes.
- **Space Complexity**: The space complexity is O(n) due to the storage of waiting times and turnaround times.

## Conclusion
The Priority Scheduling algorithm is effective for ensuring that high-priority processes are executed first. However, it can lead to the "starvation" of lower-priority processes if higher-priority processes continue to arrive.

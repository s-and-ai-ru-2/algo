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

The **Priority Scheduling** algorithm selects a process according to its priority. In the implementation below, a smaller numeric value means higher priority. Equal priorities are ordered by ascending process ID; the input does not contain arrival times, so this implementation does not use FCFS arrival order.

### Example

Consider four processes with the following burst times and priorities:
- Process 1: `10 units` (Priority 2)
- Process 2: `1 unit` (Priority 1)
- Process 3: `2 units` (Priority 3)
- Process 4: `1 unit` (Priority 4)

Using the implementation below, the execution order is Process 2, Process 1, Process 3, then Process 4. Priority 1 is highest in this example because smaller numbers come first.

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
- **Turnaround Time**: The time from a process's start in the schedule until it completes. With the zero-arrival-time assumption used here, it is waiting time plus burst time.

## Priority Scheduling Approach

In this implementation:
- A smaller numeric priority value is selected before a larger one.
- If priorities tie, the smaller process ID is selected first.
- The tuple contains only `(process_id, burst_time, priority)`, so all listed processes are treated as ready at time 0. Arrival times and CPU idle periods are not modeled.

## Code Implementation in Python

Each process is represented as `(process_id, burst_time, priority)`. The functions sort the input list in place by priority and then process ID.

### Reusable implementation

```python
from typing import List, Tuple

def calculate_wait_times(processes: List[Tuple[int, int, int]]) -> List[int]:
    """Return waiting times in the scheduled order."""
    # Smaller numbers mean higher priority; ties use ascending process ID.
    processes.sort(key=lambda x: (x[2], x[0]))
    n = len(processes)
    wait_times = [0] * n

    for i in range(1, n):
        wait_times[i] = processes[i - 1][1] + wait_times[i - 1]

    return wait_times

def calculate_turnaround_times(processes: List[Tuple[int, int, int]], wait_times: List[int]) -> List[int]:
    """Return turnaround times in the same order as processes."""
    return [processes[i][1] + wait_times[i] for i in range(len(processes))]

def calculate_avg_turnaround_time(turnaround_times: List[int]) -> float:
    """Return the mean turnaround time (requires at least one process)."""
    return sum(turnaround_times) / len(turnaround_times)

def calculate_avg_wait_time(wait_times: List[int]) -> float:
    """Return the mean waiting time (requires at least one process)."""
    return sum(wait_times) / len(wait_times)
```

### Original worked example

Run this example with the reusable implementation above. Its input is the original four-process example.

```python
processes = [(1, 10, 2), (2, 1, 1), (3, 2, 3), (4, 1, 4)]
wait_times = calculate_wait_times(processes)
turnaround_times = calculate_turnaround_times(processes, wait_times)
avg_wait_time = calculate_avg_wait_time(wait_times)
avg_turnaround_time = calculate_avg_turnaround_time(turnaround_times)

print("Execution order:", " -> ".join(str(process[0]) for process in processes))
print("Process ID | Burst Time | Priority | Waiting Time | Turnaround Time")
for i, (process_id, burst_time, priority) in enumerate(processes):
    print(f"{process_id} | {burst_time} | {priority} | {wait_times[i]} | {turnaround_times[i]}")
print(f"Average waiting time = {avg_wait_time}")
print(f"Average turnaround time = {avg_turnaround_time}")
```

## Explanation of the Code

- **Selection and ties:** `calculate_wait_times` sorts by `(priority, process_id)`. The first process in the sorted list runs first; equal priorities are resolved by process ID, not arrival order.
- **Waiting time:** The first process waits 0. Each later process waits for the sum of the earlier processes' burst times.
- **Turnaround time:** The function returns `burst_time + waiting_time` for each process.
- **Averages:** Each average is the sum of its times divided by the number of processes. The average functions require a nonempty list; on empty input they raise `ZeroDivisionError`.

## Example Output

```text
Execution order: 2 -> 1 -> 3 -> 4
Process ID | Burst Time | Priority | Waiting Time | Turnaround Time
2 | 1 | 1 | 0 | 1
1 | 10 | 2 | 1 | 11
3 | 2 | 3 | 11 | 13
4 | 1 | 4 | 13 | 14
Average waiting time = 6.25
Average turnaround time = 9.75
```

For example, Process 2 has the smallest priority number, so it runs first and waits 0. Process 1 then waits for its 1-unit burst; Process 3 waits for `1 + 10 = 11` units; Process 4 waits for `1 + 10 + 2 = 13` units.

## Boundary Behavior

One process is the smallest nonempty input. It has no predecessor, so its waiting time is 0 and its turnaround time is its burst time. This implementation has no arrival-time field: all listed processes are treated as ready at time 0, so it cannot represent a future arrival or a period when no process is available. An empty process list reaches division by zero in the average functions, so an average requires at least one process.

### Boundary case: one process

Run this case with the reusable implementation above.

```python
processes = [(7, 4, 1)]
wait_times = calculate_wait_times(processes)
turnaround_times = calculate_turnaround_times(processes, wait_times)

print("Execution order:", " -> ".join(str(process[0]) for process in processes))
print("Waiting times:", wait_times)
print("Turnaround times:", turnaround_times)
print(f"Average waiting time = {calculate_avg_wait_time(wait_times)}")
print(f"Average turnaround time = {calculate_avg_turnaround_time(turnaround_times)}")
```

Expected output:

```text
Execution order: 7
Waiting times: [0]
Turnaround times: [4]
Average waiting time = 0.0
Average turnaround time = 4.0
```

### Equal-priority tie case

The second sort key is the process ID. This example verifies that the smaller ID runs first when priorities are equal.

```python
processes = [(9, 2, 1), (3, 1, 1)]
wait_times = calculate_wait_times(processes)
turnaround_times = calculate_turnaround_times(processes, wait_times)

print("Execution order:", " -> ".join(str(process[0]) for process in processes))
print("Waiting times:", wait_times)
print("Turnaround times:", turnaround_times)
print(f"Average waiting time = {calculate_avg_wait_time(wait_times)}")
print(f"Average turnaround time = {calculate_avg_turnaround_time(turnaround_times)}")
```

Expected output:

```text
Execution order: 3 -> 9
Waiting times: [0, 1]
Turnaround times: [1, 3]
Average waiting time = 0.5
Average turnaround time = 2.0
```

## Time and Space Complexity
- **Time Complexity**: The time complexity is O(n log n) due to the sorting of processes, where n is the number of processes.
- **Space Complexity**: The space complexity is O(n) due to the storage of waiting times and turnaround times.

## Conclusion
This implementation orders the given batch by numeric priority and then process ID. It does not model arrivals over time or starvation; a scheduler that accepts new arrivals would need additional arrival-time and scheduling logic.

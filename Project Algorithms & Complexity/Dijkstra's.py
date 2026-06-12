import heapq
from collections import defaultdict
import sys

def solve_data_farm(input_text):
    # Parse the input
    lines = input_text.strip().split('\n')
    if not lines:
        return
    
    # Line 1: n and e
    n, e = map(int, lines[0].split())
    
    # Line 2: budget
    budget = int(lines[1])
    
    # Line 3: starting host
    start_host = int(lines[2])
    
    # Remaining lines: edges
    graph = defaultdict(list)
    for i in range(3, 3 + e):
        u, v, weight = lines[i].split()
        u, v, weight = int(u), int(v), float(weight)
        graph[u].append((v, weight))
        
    # Priority Queue: stores tuples of (total_latency, current_node, link_count)
    pq = [(0.0, start_host, 0)]
    
    # State tracking: min_links_to_reach[node] = minimum links used to reach this node
    min_links_to_reach = {}
    
    # Result tracking: fastest_latencies[node] = fastest valid latency from start_host
    fastest_latencies = {i: float('inf') for i in range(n)}
    
    while pq:
        latency, current_node, link_count = heapq.heappop(pq)
        
        # 1. Budget Constraint Check
        # If a budget is defined (not -1) and we exceed it, discard this path
        if budget != -1 and link_count > budget:
            continue
            
        # 2. State Optimization Check
        # If we have previously reached this node with fewer or equal links, 
        # the current path is obsolete (because it was popped later, meaning it's slower or equal in latency)
        if current_node in min_links_to_reach and min_links_to_reach[current_node] <= link_count:
            continue
            
        # Record the new minimum link count to reach this node
        min_links_to_reach[current_node] = link_count
        
        # The first time a node's state is processed successfully, it represents the absolute shortest latency
        if fastest_latencies[current_node] == float('inf'):
            fastest_latencies[current_node] = latency
            
        # 3. Relaxation Step
        for neighbor, edge_weight in graph[current_node]:
            new_latency = latency + edge_weight
            new_link_count = link_count + 1
            
            # Push the next state into the priority queue
            heapq.heappush(pq, (new_latency, neighbor, new_link_count))
            
    # Output the results
    print(f"Results from starting host {start_host} with budget {budget}:")
    for i in range(n):
        if fastest_latencies[i] == float('inf'):
            print(f"Host {i}: Unreachable")
        else:
            print(f"Host {i}: Minimum Latency = {fastest_latencies[i]}")

# Sample Input from Section 3
sample_input = """5 9
-1
0
0 1 4
0 2 2
1 2 3
2 1 1
1 3 2
1 4 3
2 3 4
2 4 5
4 3 1"""

solve_data_farm(sample_input)
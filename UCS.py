import pandas as pd
areas_data=pd.read_excel("alexandria_data.xlsx",sheet_name="areas")
fares_data=pd.read_excel("alexandria_data.xlsx",sheet_name="fares")
#graph
def build_graph(areas, fares):
    graph = {}

    for area in areas:
        graph[area] = []

    for index, row in fares.iterrows():

        start = row["from"]
        end = row["to"]
        mode = row["mode"]
        fare = row["fare"]
        graph[start].append(
            (end, float(fare), str(mode).strip().lower())
        )

    return graph
araes_name=areas_data["areas"].tolist()
gragh=build_graph(araes_name,fares_data)

# ucs
def ucs(graph, start, goal, mode_filter=None):
    if start not in graph or goal not in graph:
        return None

    if start == goal:
        return {
            "path": [start],
            "modes": [],
            "fares": [],
            "cost": 0
        }
    queue = [(0, start)]
    best_cost = {start: 0}
    parent = {}
    visited = []
    while queue:
        lowest = 0
        for i in range(len(queue)):
            if queue[i][0] < queue[lowest][0]:
                lowest = i
        cost, node = queue.pop(lowest)
        if cost != best_cost[node]:
            continue
        if node == goal:
            path = [goal]
            modes = []
            fares = []

            current = goal

            while current != start:

                previous, mode, fare = parent[current]

                modes.append(mode)
                fares.append(fare)
                path.append(previous)

                current = previous
    
            path.reverse()
            modes.reverse()
            fares.reverse()
    
            return {
                "path": path,
                "modes": modes,
                "fares": fares,
                "cost": cost
            }
        if node not in visited:
            visited.append(node)
            for neighbor, weight, mode in graph[node]:
                if mode_filter is not None and mode != mode_filter:
                    continue
                if neighbor not in visited:
                    new_cost = cost + weight
                    if new_cost < best_cost.get(neighbor, float("inf")):
                        best_cost[neighbor] = new_cost
                        parent[neighbor] = (node,mode,weight)
                        queue.append((new_cost, neighbor))

    return None
def find_all_routes(start, goal):

    options = [
        ("Cheapest (All modes)", None),
        ("Microbus only", "microbus"),
        ("Tram only", "tram"),
        ("Bus only", "bus"),
        ("Taxi only", "taxi")
    ]
    results = []

    
    for name, mode in options:

        
        result = ucs(build_graph, start, goal, mode)

        
        if result is not None:

        
            result["option"] = name

        
            results.append(result)

        else:

            
            results.append({
                "option": name,
                "path": None,
                "modes": None,
                "fares": None,
                "cost": None
            })
    results.sort(
        key=lambda x: (
            x["cost"] is None,
            x["cost"] if x["cost"] is not None else float("inf")
        )
    )

    return results

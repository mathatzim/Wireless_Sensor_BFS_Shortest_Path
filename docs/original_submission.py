# The network of the nodes presented using a dictionary
# The key being the node and the value being the nodes that each node can send data

graph = { "0" : ["1", "2"],
        "1" : ["2"],
        "2" : ["0", "3"],
        "3" : ["4"],
        "4" : []
         }

# The function to find the shortest path between two nodes of the graph
def bfs_sp(graph, starting_node, end_node):
    visited = []
# A queue that starts with the starting given node and will be used later to traverse the graph    
    my_queue = [[starting_node]]
# If the two given nodes are the same then print a related message   
    if starting_node == end_node:
        print("Same Node")
        return
# Using a while loop to traverse the graph utilizing the previous made queue    
    while my_queue:
        path = my_queue.pop(0)
        node = path[-1]
# A condition to check if the current node is not visited        
        if node not in visited:
            neighbours = graph[node]
            # A for loop to iterate over the neighbours of each node            
            for neighbour in neighbours:
               new_path = list(path)
               new_path.append(neighbour)
               my_queue.append(new_path)
# After checking the neighbours of the node we check if one of the neighbours is the end node              
               if neighbour == end_node:
                    print("Shortest path = ", *new_path)
                    return
            visited.append(node)
            
# if the starting node given can not reach the end node a related message   
    print("This path can not exist")
    return  



#Using the function giving all 3 neccessary arguments :graph, starting_node, ending_node
bfs_sp(graph, '3', '0')
         







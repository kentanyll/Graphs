#!/usr/bin/env python3

import sys
import logging

log = logging.getLogger(__name__)

from math import inf
#Georgii Korsakov

def warshall(adjlist):
    '''
    Returns an NxN matrix that contains the result of running warshall's
    algorithm.

    Pre: adjlist is not empty.
    '''
    matrix  = adjlist.adjacency_matrix()
    n = adjlist.node_cardinality()
    matrix = [[True if x != inf else False for x in row] for row in matrix]
    for i in range(n):
        matrix[i][i] = True
    for i in range(n):
        for y in range(n):
            for x in range(n):
                if matrix[y][x] or (matrix[y][i] and matrix[i][x]):
                    matrix[y][x] = True
    return matrix

def floyd(adjlist):
    '''
    Returns an NxN matrix that contains the result of running Floyd's algorithm.

    Pre: adjlist is not empty.
    '''
    matrix  = adjlist.adjacency_matrix()
    n = adjlist.node_cardinality()
    for i in range(n):
        matrix[i][i] = 0
    for i in range(n):
        for y in range(n):
            for x in range(n):
                if matrix[y][x] > matrix[y][i] + matrix[i][x]:
                    matrix[y][x] = matrix[y][i] + matrix[i][x]
    return matrix

def dijkstra(adjlist, start_node):
    '''
    Returns the result of running Dijkstra's algorithm as two N-length lists:
    1) distance d: here, d[i] contains the minimal cost to go from the node
    named `start_node` to the i:th node in the adjacency list.
    2) edges e: here, e[i] contains the node name that the i:th node's shortest
    path originated from.

    If the index i refers to the start node, set the associated values to None.

    Pre: start_node is a member of adjlist.

    === Example ===
    Suppose that we have the following adjacency matrix:

      a b c
    -+-----
    a|* 1 2
    b|* * 2
    c|* * *

    For start node "a", the expected output would then be:

    d: [ None, 1, 2]
    e: [ None, 'a', 'a' ]
    '''
    def relax(u, v, weight, d, e):
        if d[v] > d[u] + weight:
            d[v] = d[u] + weight
            e[v] = u
    def extract_min(Q, d):
        min_index = Q[0]
        for index in Q:
            if d[index] < d[min_index]:
                min_index = index
        Q.remove(min_index)
        return min_index
    
    n = adjlist.node_cardinality()
    name_to_index = adjlist.name_to_index()
    index_to_name = adjlist.index_to_name()
    d = [sys.maxsize] * n
    e = [None] * n
    Q = [i for i in range(n)]
    start_index = adjlist.name_to_index()[start_node]
    d[start_index] = 0
    while Q:
        u = extract_min(Q, d)
        for _, v, weight in adjlist.get_neighbors(index_to_name[u]):
            v = name_to_index[v]
            if v in Q:
                relax(u, v, weight, d, e)
    e[:] = [index_to_name[i] if i is not None else None for i in e]
    d[start_index] = None
    e[start_index] = None
    return d, e

    

def prim(adjlist, start_node):
    '''
    Returns the result of running Prim's algorithm as two N-length lists:
    1) lowcost l: here, l[i] contains the weight of the cheapest edge to connect
    the i:th node to the minimal spanning tree that started at `start_node`.
    2) closest c: here, c[i] contains the node name that the i:th node's
    cheapest edge orignated from. 

    If the index i refers to the start node, set the associated values to None.

    Pre: adjlist is setup as an undirected graph and start_node is a member.

    === Example ===
    Suppose that we have the following adjacency matrix:

      a b c
    -+-----
    a|* 1 3
    b|1 * 1
    c|3 1 *

    For start node "a", the expected output would then be:

    l: [ None, 1, 1]
    c: [ None, 'a', 'b' ]
    '''
    def update(adjlist, node, l, c, name_to_index, unexplored):
        unexplored.remove(name_to_index[node])
        for _, v, weight in adjlist.get_neighbors(node):
            v = name_to_index[v]
            if v in unexplored and weight < l[v]:
                l[v] = weight
                c[v] = node

    n = adjlist.node_cardinality()
    name_to_index = adjlist.name_to_index()
    index_to_name = adjlist.index_to_name()
    l = [sys.maxsize] * n
    c = [None] * n
    start_index = name_to_index[start_node]
    unexplored = [i for i in range(n)]

    update(adjlist, start_node, l, c, name_to_index, unexplored)
    while unexplored:
        u = min(unexplored, key = lambda index: l[index])

        u_name = index_to_name[u]
        update(adjlist, u_name, l, c, name_to_index, unexplored)

    l[start_index] = None
    c[start_index] = None
    return l, c


if __name__ == "__main__":
    logging.critical("module contains no main")
    sys.exit(1)

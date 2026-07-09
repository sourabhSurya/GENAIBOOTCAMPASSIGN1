"""
LangGraph compatibility layer for older Python versions.

This module provides a simplified implementation of LangGraph's StateGraph
for environments with Python < 3.8, allowing the core workflow to function
without external LangGraph dependencies.
"""

from typing import Dict, Any, Callable, Optional


class START:
    """Marker for graph start node."""
    pass


class END:
    """Marker for graph end node."""
    pass


class StateGraph:
    """
    Simplified state graph implementation compatible with Python 3.7.
    
    This mimics LangGraph's StateGraph behavior for our specific use case.
    """
    
    def __init__(self, state_type=dict):
        """Initialize the state graph."""
        self.state_type = state_type
        self.nodes = {}
        self.edges = []
        self.conditional_edges = {}
    
    def add_node(self, name: str, node: Callable):
        """Add a node (agent) to the graph."""
        self.nodes[name] = node
    
    def add_edge(self, source, target):
        """Add an unconditional edge between nodes."""
        if source != START and source != END:
            self.edges.append((source, target))
        else:
            self.edges.append((source, target))
    
    def add_conditional_edges(self, source: str, condition: Callable, mapping: Dict[str, str]):
        """Add conditional edges based on a condition function."""
        self.conditional_edges[source] = (condition, mapping)
    
    def compile(self):
        """Compile the graph into an executable form."""
        return CompiledGraph(self.nodes, self.edges, self.conditional_edges)


class CompiledGraph:
    """
    Compiled graph that can be invoked with state.
    """
    
    def __init__(self, nodes: Dict, edges: list, conditional_edges: Dict):
        """Initialize compiled graph."""
        self.nodes = nodes
        self.edges = edges
        self.conditional_edges = conditional_edges
        self._build_adjacency()
    
    def _build_adjacency(self):
        """Build adjacency map from edges."""
        self.next_node = {}
        for source, target in self.edges:
            if source != START:
                self.next_node[source] = target
            else:
                self.next_node["__start__"] = target
    
    def invoke(self, state: Dict[str, Any]) -> Dict[str, Any]:
        """
        Execute the workflow with the given state.
        
        Args:
            state: Initial state dictionary
            
        Returns:
            Final state after workflow execution
        """
        current = state
        current_node = self.next_node.get("__start__", None)
        
        visited = set()
        max_iterations = 100  # Prevent infinite loops
        iteration = 0
        
        while current_node and current_node != END and iteration < max_iterations:
            iteration += 1
            
            if current_node in visited:
                print(f"Warning: Circular dependency detected at node {current_node}")
                break
            
            visited.add(current_node)
            
            # Execute the node
            if current_node in self.nodes:
                node_func = self.nodes[current_node]
                current = node_func(current)
            
            # Determine next node
            next_node = None
            
            # Check for conditional edges
            if current_node in self.conditional_edges:
                condition_func, mapping = self.conditional_edges[current_node]
                condition_result = condition_func(current)
                next_node = mapping.get(condition_result, END)
            else:
                # Use regular edges
                next_node = self.next_node.get(current_node, END)
            
            current_node = next_node
        
        if iteration >= max_iterations:
            print("Warning: Graph execution exceeded maximum iterations")
        
        return current

"""
Agents for UI Regression Testing
Each agent handles a specific part of the comparison workflow.
"""

from .agent_0_super_agent import agent_0_node
from .agent_1_design_inspector import agent_1_node
from .agent_2_website_inspector import agent_2_node
from .agent_3_visual_comparator import agent_3_node

__all__ = [
    'agent_0_node',
    'agent_1_node', 
    'agent_2_node',
    'agent_3_node'
]

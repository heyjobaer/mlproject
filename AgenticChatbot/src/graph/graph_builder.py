from langgraph.graph import END, START, StateGraph
from src.nodes.basic_chatbot_node import BasicChatbotNode
from src.state.state import State
from src.tools.search_tool import create_tool_node, get_tools
from langgraph.prebuilt import tools_condition, ToolNode
from src.nodes.chatbot_with_tool_node import ChatbotWithToolNode
class GraphBuilder:
    def __init__(self, model):
        self.llm = model
        self.graph_builder = StateGraph(State)
    
    def chabot_with_tools_build_graph(self):
        """
        Builds an advanced chatbot graph with tool integration. This method creates a chatbot graph that includes both a chatbot
        node and a tool node. It defines tools, initializes the chatbot with tool capabiliteis, and sets up 
        conditional and direct edges between nodes.
        The chatbot nodes is set as the entry point.
        """
        tools = get_tools()
        tool_node = create_tool_node(tools)
        llm = self.llm
        
        obj_chatbot_with_node = ChatbotWithToolNode(llm)
        chabot_node = obj_chatbot_with_node.create_chatbot(tools)
        
        
        self.graph_builder.add_node('chatbot', chabot_node)
        self.graph_builder.add_node('tools', tool_node)
        self.graph_builder.add_edge(START, 'chatbot')
        self.graph_builder.add_conditional_edges('chatbot',  tools_condition)
        self.graph_builder.add_edge('tools', 'chatbot')
    
    def basic_chatbot_build_graph (self) :
        """Builds a basic chatbot graph using LangGraph.
        This method initializes a chatbot node using the "BasicChatbotNode" class 
        and integrates it into the graph. The chatbot node is set as both the
        entry and exit point of the graph."""
        
        self.basic_chatbot_node = BasicChatbotNode(self.llm)
        
        self.graph_builder.add_node("chatbot", self.basic_chatbot_node.process)
        self.graph_builder.add_edge(START, "chatbot")
        self. graph_builder.add_edge("chatbot", END)
    
    def setup_graph(self, usecase: str):
        """
        Setup graph for the selected usecases
        """
        if usecase == "Basic Chatbot":
            self.basic_chatbot_build_graph()
        if usecase == 'Chatbot with web':
            self.chabot_with_tools_build_graph()
        return self.graph_builder.compile()

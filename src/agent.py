from typing import Annotated, Literal, TypedDict
import logging
from langchain_core.messages import HumanMessage, AIMessage, ToolMessage, BaseMessage
from langchain_openai import ChatOpenAI
from langchain_core.tools import tool
from langgraph.graph import StateGraph, END
from langgraph.prebuilt import ToolNode

from src.database import query_inventory
from src.vector_store import get_retriever

# Configure logging
logger = logging.getLogger(__name__)

# --- Define Tools ---

@tool
def check_inventory_tool(query: str) -> str:
    """
    Useful for checking stock levels, SKU location, or availability of a part.
    Input should be a part name or SKU.
    """
    try:
        return query_inventory(query)
    except Exception as e:
        logger.error(f"Inventory tool error: {e}")
        return f"❌ Error checking inventory: {str(e)}"

@tool
def lookup_specs_tool(query: str) -> str:
    """
    Useful for looking up technical specifications, voltage, compliance, 
    or ISO standards from PDF datasheets.
    """
    try:
        retriever = get_retriever()
        docs = retriever.invoke(query)
        
        if not docs:
            return "❌ No specifications found in uploaded PDFs. Please upload technical datasheets."
        
        # Citation Enforcement
        result_text = "📄 **Technical Specifications from Datasheets:**\n"
        for doc in docs:
            source = doc.metadata.get('source', 'Unknown PDF')
            page = doc.metadata.get('page', 'Unknown Page')
            result_text += f"\n**Source:** {source} (Page {page})\n{doc.page_content}\n---\n"
        
        return result_text
    except ValueError as e:
        logger.warning(f"Specs lookup error: {e}")
        return f"⚠️ {str(e)}"
    except Exception as e:
        logger.error(f"Specs tool error: {e}")
        return f"❌ Error accessing specs: {str(e)}"

# --- Define State & Graph ---

class AgentState(TypedDict):
    messages: list

def agent_node(state: AgentState) -> dict:
    """
    The Brain: Decides what to do next based on conversation context.
    """
    try:
        messages = state['messages']
        model = ChatOpenAI(model="gpt-4o", temperature=0)  # Low temp for precision
        
        # Bind tools to the model
        tools = [check_inventory_tool, lookup_specs_tool]
        model_with_tools = model.bind_tools(tools)
        
        response = model_with_tools.invoke(messages)
        return {"messages": [response]}
    except Exception as e:
        logger.error(f"Agent node error: {e}")
        from langchain_core.messages import AIMessage
        error_message = AIMessage(
            content=f"❌ Error processing request: {str(e)}"
        )
        return {"messages": [error_message]}

def should_continue(state: AgentState) -> Literal["tools", "__end__"]:
    """
    Conditional Logic: If tool calls exist, go to tools, else end.
    """
    last_message = state['messages'][-1]
    if hasattr(last_message, 'tool_calls') and last_message.tool_calls:
        return "tools"
    return "__end__"

# Build the Graph
workflow = StateGraph(AgentState)

workflow.add_node("agent", agent_node)
workflow.add_node("tools", ToolNode([check_inventory_tool, lookup_specs_tool]))

workflow.set_entry_point("agent")

workflow.add_conditional_edges(
    "agent",
    should_continue,
    {
        "tools": "tools",
        "__end__": END
    }
)

workflow.add_edge("tools", "agent")

app = workflow.compile()
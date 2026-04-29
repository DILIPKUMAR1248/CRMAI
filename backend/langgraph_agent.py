from langgraph.graph import StateGraph, END
from langchain_core.messages import HumanMessage, AIMessage
from langchain_groq import ChatGroq
from typing import TypedDict, List, Annotated
import os
from dotenv import load_dotenv

# Import tools
from tools.log_interaction import log_interaction
from tools.edit_interaction import edit_interaction
from tools.get_history import get_hcp_history
from tools.suggest_next import suggest_next_action
from tools.summarize import summarize_interactions

load_dotenv()

class AgentState(TypedDict):
    messages: Annotated[List, "messages"]
    extracted_data: dict
    action: str

def initialize_agent():
    """Initialize the LangGraph agent with Groq LLM and tools"""
    
    # Initialize Groq LLM
    llm = ChatGroq(
        model="gemma2-9b-it",
        temperature=0.1,
        groq_api_key=os.getenv("GROQ_API_KEY")
    )
    
    # Define the extraction function
    def extract_interaction_info(state: AgentState) -> AgentState:
        """Extract structured data from user message"""
        messages = state["messages"]
        user_message = messages[-1].content if messages else ""
        
        # Create extraction prompt
        extraction_prompt = f"""
        Extract the following information from this message about a healthcare professional interaction:
        Message: "{user_message}"
        
        Extract and return in JSON format:
        - hcp_name: The healthcare professional's name
        - interaction_type: Type of interaction (visit, call, email, meeting, etc.)
        - notes: Main content/discussion points
        - sentiment: Overall sentiment (positive, negative, neutral, interested, concerned, etc.)
        - follow_up: Any follow-up actions or timeline mentioned
        
        If any field is not clearly mentioned, use "Not specified" for that field.
        """
        
        try:
            extraction_result = llm.invoke(extraction_prompt)
            # Parse the extraction result
            import json
            import re
            
            # Extract JSON from the response
            json_match = re.search(r'\{.*\}', extraction_result.content, re.DOTALL)
            if json_match:
                extracted = json.loads(json_match.group())
            else:
                # Fallback extraction
                extracted = {
                    "hcp_name": "Not specified",
                    "interaction_type": "Not specified", 
                    "notes": user_message,
                    "sentiment": "Not specified",
                    "follow_up": "Not specified"
                }
        except Exception as e:
            # Fallback on error
            extracted = {
                "hcp_name": "Not specified",
                "interaction_type": "Not specified",
                "notes": user_message,
                "sentiment": "Not specified", 
                "follow_up": "Not specified"
            }
        
        state["extracted_data"] = extracted
        return state
    
    def determine_action(state: AgentState) -> AgentState:
        """Determine what action to take based on extracted data"""
        messages = state["messages"]
        user_message = messages[-1].content if messages else ""
        extracted = state["extracted_data"]
        
        # Create action determination prompt
        action_prompt = f"""
        Based on this user message and extracted data, determine what action to take:
        
        User Message: "{user_message}"
        Extracted Data: {extracted}
        
        Available actions:
        1. "log" - Save this as a new interaction
        2. "edit" - Update an existing interaction (if ID mentioned)
        3. "history" - Get interaction history for an HCP
        4. "suggest" - Suggest next action for an HCP
        5. "summarize" - Summarize interactions with an HCP
        6. "chat" - Just respond conversationally
        
        Return only the action name (one word).
        """
        
        try:
            action_result = llm.invoke(action_prompt)
            action = action_result.content.strip().lower()
            
            # Ensure valid action
            valid_actions = ["log", "edit", "history", "suggest", "summarize", "chat"]
            if action not in valid_actions:
                action = "log"  # Default to logging
                
        except Exception:
            action = "log"  # Default to logging on error
        
        state["action"] = action
        return state
    
    def execute_action(state: AgentState) -> AgentState:
        """Execute the determined action"""
        action = state.get("action", "log")
        extracted = state["extracted_data"]
        messages = state["messages"]
        
        result = ""
        
        if action == "log":
            # Log the interaction
            result = log_interaction.invoke({
                "hcp_name": extracted.get("hcp_name", "Not specified"),
                "interaction_type": extracted.get("interaction_type", "general"),
                "notes": extracted.get("notes", ""),
                "sentiment": extracted.get("sentiment", ""),
                "follow_up": extracted.get("follow_up", "")
            })
            
        elif action == "history":
            # Get HCP history
            hcp_name = extracted.get("hcp_name", "Not specified")
            result = get_hcp_history.invoke({"hcp_name": hcp_name})
            
        elif action == "suggest":
            # Suggest next action
            hcp_name = extracted.get("hcp_name", "Not specified")
            result = suggest_next_action.invoke({"hcp_name": hcp_name})
            
        elif action == "summarize":
            # Summarize interactions
            hcp_name = extracted.get("hcp_name", "Not specified")
            result = summarize_interactions.invoke({"hcp_name": hcp_name})
            
        elif action == "chat":
            # Just chat conversationally
            chat_prompt = f"Respond helpfully to this message: {messages[-1].content}"
            response = llm.invoke(chat_prompt)
            result = response.content
        
        else:
            result = "I'm not sure how to handle that request. Please try logging an interaction."
        
        # Add AI response to messages
        messages.append(AIMessage(content=result))
        state["messages"] = messages
        
        return state
    
    # Create the graph
    workflow = StateGraph(AgentState)
    
    # Add nodes
    workflow.add_node("extract", extract_interaction_info)
    workflow.add_node("determine_action", determine_action)
    workflow.add_node("execute", execute_action)
    
    # Add edges
    workflow.set_entry_point("extract")
    workflow.add_edge("extract", "determine_action")
    workflow.add_edge("determine_action", "execute")
    workflow.add_edge("execute", END)
    
    # Compile the graph
    app = workflow.compile()
    
    return app

# Initialize agent once at module load
_agent = None

def get_agent():
    global _agent
    if _agent is None:
        _agent = initialize_agent()
    return _agent

def process_message(message: str) -> dict:
    """Process a user message through the agent"""
    app = get_agent()
    
    initial_state = {
        "messages": [HumanMessage(content=message)],
        "extracted_data": {}
    }
    
    try:
        result = app.invoke(initial_state)
        
        # Get the AI response
        ai_messages = [msg for msg in result["messages"] if isinstance(msg, AIMessage)]
        ai_response = ai_messages[-1].content if ai_messages else "Sorry, I couldn't process that request."
        
        # Check if an interaction was logged
        interaction_data = None
        if "Successfully logged interaction" in ai_response:
            interaction_data = result["extracted_data"]
        
        return {
            "response": ai_response,
            "interaction": interaction_data
        }
        
    except Exception as e:
        return {
            "response": f"Error processing message: {str(e)}",
            "interaction": None
        }

from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from langgraph.graph import StateGraph, END
from state import ContractState
from agents import parsing_agent, financial_agent

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# LangGraph Engine Mapping
workflow = StateGraph(ContractState)
workflow.add_node("parser", parsing_agent)
workflow.add_node("financial", financial_agent)

workflow.set_entry_point("parser")

def router(state):
    return state.get("next_agent", "END")

workflow.add_conditional_edges("parser", router, {"financial": "financial", "END": END})
workflow.add_conditional_edges("financial", router, {"END": END})

compiled_graph = workflow.compile()

@app.post("/simulate")
async def simulate_contract(file: UploadFile = File(...)):
    # File content ko binary se string text me decode karna takki AI ise read kar sake
    binary_content = await file.read()
    decoded_text = binary_content.decode("utf-8", errors="ignore")
    
    initial_state = {
        "raw_text": decoded_text if decoded_text.strip() else "Empty or binary contract layout stream.",
        "file_name": file.filename,
        "telemetry_logs": []
    }
    
    final_output = compiled_graph.invoke(initial_state)
    return final_output
from typing import Dict, List, Any, TypedDict

class ContractState(TypedDict):
    raw_text: str
    file_name: str
    parsed_sections: Dict[str, str]
    classified_clauses: List[Dict[str, Any]]
    financial_analysis: Dict[str, Any]
    simulated_timeline: List[Dict[str, Any]]
    telemetry_logs: List[str]
    next_agent: str
    
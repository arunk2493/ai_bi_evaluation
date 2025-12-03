import pytest
from agents.conversational_agent import ConversationalAgent
from agents.kpi_agent import KPIAgent
from agents.diagnostic_agent import DiagnosticAgent
from agents.simulation_agent import SimulationAgent
from agents.orchestration_agent import OrchestrationAgent
from utils.json_loader import load_json
from config.settings import DATA_PATH

@pytest.fixture
def agents():
    conv = ConversationalAgent()
    kpi = KPIAgent()
    diag = DiagnosticAgent()
    sim = SimulationAgent()
    orch = OrchestrationAgent(conv, kpi, diag, sim)
    return conv, kpi, diag, sim, orch

@pytest.fixture
def queries():
    return load_json(f"{DATA_PATH}/queries.json")

@pytest.fixture
def expected():
    return load_json(f"{DATA_PATH}/expected_answers.json")

@pytest.fixture
def personas():
    return load_json(f"{DATA_PATH}/personas.json")

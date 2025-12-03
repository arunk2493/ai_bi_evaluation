class OrchestrationAgent:
    def __init__(self, conversational, kpi, diagnostic, simulation):
        self.conv = conversational
        self.kpi = kpi
        self.diagnostic = diagnostic
        self.sim = simulation

    def run(self, query):
        if "why" in query:
            return self.diagnostic.run(query)
        if "simulate" in query:
            return self.sim.run(query)
        if "sales" in query or "inventory" in query:
            return self.kpi.run(query)
        return self.conv.run(query)

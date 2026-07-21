import unittest
from app_simulator.simulator import ECommerceSimulator
from pipeline.state import AgentState
from pipeline.graph import run_pipeline

class TestAgentOpsPipeline(unittest.TestCase):
    def test_full_pipeline_execution(self):
        sim = ECommerceSimulator()
        state = AgentState()

        # Tick simulator 20 times to simulate progressive failure
        for _ in range(20):
            sim.generate_tick()

        # Process all ticks sequentially through the pipeline
        for _ in range(20):
            state = run_pipeline(state)

        self.assertEqual(state.predicted_failure_mode, "MEMORY_LEAK")
        self.assertIsNotNone(state.incident_id)
        self.assertIn(state.severity, ("P1", "P2"))
        self.assertEqual(state.root_cause_service, "payment-svc")
        self.assertEqual(state.selected_runbook, "knowledge_base/runbooks/memory_leak.sh")

if __name__ == "__main__":
    unittest.main()

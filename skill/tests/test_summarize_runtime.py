import importlib.util
from pathlib import Path
import unittest

script = Path(__file__).resolve().parents[1] / "scripts/summarize_runtime.py"
spec = importlib.util.spec_from_file_location("summarize_runtime", script)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


def command(code):
    return {"type": "item.completed", "item": {
        "type": "command_execution", "exit_code": code,
        "command": "cat /example/demo/SKILL.md"
    }}


class RuntimeTests(unittest.TestCase):
    def test_failed_read_is_inconclusive(self):
        result = module.summarize([command(1), {"type": "turn.completed"}], "demo")
        self.assertEqual(result["skill_read_evidence"], "inconclusive")
        self.assertEqual(result["turn"], "completed")

    def test_successful_read_is_observed(self):
        self.assertEqual(module.summarize([command(0)], "demo")["skill_read_evidence"], "observed")

    def test_echo_is_not_read_evidence(self):
        event = command(0)
        event["item"]["command"] = "echo /example/demo/SKILL.md"
        self.assertEqual(module.summarize([event], "demo")["skill_read_evidence"], "inconclusive")

    def test_spawn_does_not_prove_role(self):
        events = [{"type": "item.completed", "item": {
            "type": "collab_tool_call", "tool": "spawn_agent",
            "status": "completed", "receiver_thread_ids": ["child"]
        }}]
        meta = [{"type": "session_meta", "payload": {
            "id": "child", "source": {"subagent": {"thread_spawn": {"agent_role": None}}}
        }}]
        result = module.summarize(events, child_metadata=meta, expected_role="reviewer")
        self.assertEqual(result["spawn"], "completed")
        self.assertEqual(result["custom_role"], "inconclusive")
        meta[0]["payload"]["source"]["subagent"]["thread_spawn"]["agent_role"] = "reviewer"
        self.assertEqual(module.summarize(events, child_metadata=meta, expected_role="reviewer")["custom_role"], "observed")
        meta[0]["payload"]["id"] = "other"
        self.assertEqual(module.summarize(events, child_metadata=meta, expected_role="reviewer")["custom_role"], "inconclusive")

    def test_failed_turn_takes_precedence(self):
        result = module.summarize([{"type": "turn.completed"}, {"type": "turn.failed"}])
        self.assertEqual(result["turn"], "failed")


if __name__ == "__main__":
    unittest.main()

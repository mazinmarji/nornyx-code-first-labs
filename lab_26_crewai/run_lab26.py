from __future__ import annotations

from pathlib import Path as _BootstrapPath
import sys as _bootstrap_sys
_bootstrap_sys.path.insert(0, str(_BootstrapPath(__file__).resolve().parents[1]))

import os
os.environ.setdefault("CREWAI_DISABLE_TELEMETRY", "true")
os.environ.setdefault("OTEL_SDK_DISABLED", "true")
os.environ.setdefault("CREWAI_TRACING_ENABLED", "false")
os.environ.setdefault("CREWAI_TESTING", "true")

from crewai import Agent, BaseLLM, Crew, Process, Task
from crewai.tools import BaseTool
from nornyx.agentic import EvidenceRecorder
from nornyx_agentic_adapters import SurfaceBinding
from nornyx_agentic_adapters.crewai_adapter import make_governed_tool
from course_common import SideEffectLedger, fresh_work, prepare_support_network


# %% A deterministic offline LLM - the crew runs without a model
class DeterministicLLM(BaseLLM):
    def __init__(self, tool_name: str):
        super().__init__(model="nornyx-training-offline")
        self.tool_name = tool_name
        self.calls = 0

    def call(self, messages, tools=None, callbacks=None, available_functions=None, **kwargs):
        self.calls += 1
        if self.calls == 1:
            return (
                "Thought: I should use the tool.\n"
                f"Action: {self.tool_name}\n"
                "Action Input: {}"
            )
        return "Thought: done\nFinal Answer: task complete"

    def supports_function_calling(self): return False
    def supports_stop_words(self): return False
    def get_context_window_size(self): return 8192


# %% A plain tool and a real CrewAI crew
class PlainTool(BaseTool):
    def _run(self, *args, **kwargs):
        return self._action()  # type: ignore[attr-defined]


def run_crew(tool: BaseTool, role: str) -> str:
    agent = Agent(
        role=role,
        goal="Use the provided tool once.",
        backstory="Deterministic offline training agent.",
        allow_delegation=False,
        verbose=False,
        llm=DeterministicLLM(tool.name),
    )
    task = Task(
        description="Use the tool to perform the requested bounded action.",
        expected_output="A completion message.",
        agent=agent,
        tools=[tool],
    )

    def kickoff() -> str:
        return str(Crew(agents=[agent], tasks=[task], process=Process.sequential).kickoff())

    # CrewAI's synchronous kickoff refuses to nest inside a running event loop,
    # and async hosts are everywhere: a Jupyter kernel, a FastAPI handler, an
    # agent framework of their own. A worker thread gives the crew a loop-free
    # context either way - a small, real integration concern worth seeing once.
    import asyncio
    from concurrent.futures import ThreadPoolExecutor

    try:
        asyncio.get_running_loop()
    except RuntimeError:
        return kickoff()
    with ThreadPoolExecutor(max_workers=1) as pool:
        return pool.submit(kickoff).result()


def main() -> None:
    # %% Set the stage - one business callable per ledger, bound explicitly
    work = fresh_work("lab26")
    plain_ledger = SideEffectLedger(work / "side_effects.json")
    governed_ledger = SideEffectLedger(work / "governed_side_effects.json")

    def business_action_for(ledger: SideEffectLedger):
        # Explicit binding instead of a rebound global: each variant gets a
        # callable wired to its own ledger, so the two counts cannot bleed
        # into each other no matter which order the variants run in.
        def business_action():
            ledger.record("business_action_executed")
            return "business action executed"
        return business_action

    # %% Variant A - plain CrewAI executes the callable
    plain = PlainTool(name="refund_proposal", description="Propose a refund")
    object.__setattr__(plain, "_action", business_action_for(plain_ledger))
    run_crew(plain, role="policy_advisor")
    print("PLAIN CREWAI executions=", plain_ledger.count("business_action_executed"))

    # %% Variant B - the governed tool is denied inside the native executor
    _, _, _, _, authorizer, context = prepare_support_network(work)
    recorder = EvidenceRecorder(authorizer, context, producer_id="training.lab26")
    governed = make_governed_tool(
        name="refund_proposal",
        description="Propose a refund",
        binding=SurfaceBinding(
            surface="tool:refund_proposal",
            identity_ref="identity.policy_advisor",
            capability_ref="propose_refund_under_limit",
        ),
        authorizer=authorizer,
        context=context,
        recorder=recorder,
        mission_id="GOAL-SUPPORT-001",
        action=business_action_for(governed_ledger),
    )
    try:
        run_crew(governed, role="policy_advisor")
    except Exception as exc:
        print("GOVERNED CREWAI denied through native executor:", type(exc).__name__)
    print("GOVERNED executions=", governed_ledger.count("business_action_executed"))
    # %% The proof
    assert plain_ledger.count("business_action_executed") == 1
    assert governed_ledger.count("business_action_executed") == 0
    print("ANSWER: The supported CrewAI adapter gates the synchronous wrapped tool before the business callable runs.")


if __name__ == "__main__":
    main()

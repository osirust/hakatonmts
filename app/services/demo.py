from __future__ import annotations

from app.models.schemas import DemoScenarioResult


def demo_scenarios() -> list[DemoScenarioResult]:
    return [
        DemoScenarioResult(
            scenario_id="rules-rag",
            title="Rules and deadlines walkthrough",
            prompt="What deadlines and team risks are in the hackathon rules PDF?",
            expected_route="rag",
            notes="Use this after ingesting the rules excerpt or the real PDF.",
        ),
        DemoScenarioResult(
            scenario_id="code-plan",
            title="API implementation request",
            prompt="Design the FastAPI integration and write the first test for /router/chat.",
            expected_route="code",
            notes="Shows that the router picks the code specialist.",
        ),
        DemoScenarioResult(
            scenario_id="screen-vision",
            title="Screenshot inspection",
            prompt="I uploaded a UI screenshot. What is broken and what should we improve before the demo?",
            expected_route="vision",
            notes="Attach an image document_id to force the vision path.",
        ),
    ]


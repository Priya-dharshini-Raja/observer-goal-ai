
from orchestrator import adaptive_analysis, generate_observer_report
from unittest.mock import patch
import orchestrator

def test_adaptive_analysis_general_goal():
    content = (
        "The website uses authentication. "
        "The company earns revenue through subscriptions. "
        "The application uses a REST API. "
        "The website has simple navigation."
    )

    query = "Give me a general overview of this content"

    result = adaptive_analysis(content, query)

    assert "goal_detection" in result
    assert "selected_agent_count" in result
    assert "analysis_results" in result

    assert result["selected_agent_count"] == 4


def test_generate_observer_report():

    content = (
        "The website stores passwords without encryption. "
        "The company earns revenue through subscriptions."
    )

    query = "Analyze this website from a security perspective."

    result = adaptive_analysis(content, query)

    report = generate_observer_report(result)

    assert "primary_goal" in report
    assert "goal_weights" in report
    assert "findings" in report
    assert "finding_groups" in report

    assert report["selected_agent_count"] >= 1


def test_report_finding_structure():

    content = (
        "The website stores passwords without encryption."
    )

    query = "Analyze security vulnerabilities."

    result = adaptive_analysis(content, query)

    report = generate_observer_report(result)

    for finding in report["findings"]:

        assert "observation" in finding
        assert "goal" in finding
        assert "priority" in finding
        assert "agent" in finding

def test_agent_failure_does_not_stop_other_agents():

    content = "The website uses authentication and a REST API."
    query = "Give me a general overview of this content"

    with patch.object(
        orchestrator,
        "technical_analysis_agent",
        side_effect=Exception("Technical agent failed")
    ):

        result = orchestrator.adaptive_analysis(content, query)

    assert result["selected_agent_count"] == 4
    assert result["successful_agent_count"] == 3
    assert result["failed_agent_count"] == 1

    assert len(result["analysis_results"]) == 3
    assert len(result["agent_errors"]) == 1

    assert result["agent_errors"][0]["goal"] == "technical"
    assert result["agent_errors"][0]["status"] == "failed"

def test_report_includes_agent_failure():
    content = "The website uses authentication and a REST API."
    query = "Give me a general overview of this content"

    with patch.object(
        orchestrator,
        "technical_analysis_agent",
        side_effect=Exception("Technical agent failed")
    ):
        adaptive_result = orchestrator.adaptive_analysis(
            content, query
        )
    report = orchestrator.generate_observer_report(
        adaptive_result
    )
    assert report["successful_agent_count"] == 3
    assert report["failed_agent_count"] == 1
    assert len(report["agent_errors"]) == 1
    assert report["agent_errors"][0]["goal"] == "technical"

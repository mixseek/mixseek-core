"""Unit tests for bundled member agent configuration loader.

Tests the BundledMemberAgentLoader class which loads standard member agent configurations
from package resources.
"""

from pathlib import Path

import pytest

from mixseek.config.bundled_member_agents import BundledMemberAgentError, BundledMemberAgentLoader


class TestBundledMemberAgentLoader:
    """Tests for bundled member agent configuration loader."""

    def test_load_plain_agent_success(self, tmp_path: Path) -> None:
        """Test successful loading of plain agent."""
        loader = BundledMemberAgentLoader(workspace=tmp_path)
        settings = loader.load("plain")

        assert settings.agent_name == "plain"
        assert settings.agent_type == "plain"
        assert "gemini-flash-lite-latest" in settings.model
        assert settings.system_instruction  # Now str | None, check it's truthy

    def test_load_web_search_agent_success(self, tmp_path: Path) -> None:
        """Test successful loading of web-search agent."""
        loader = BundledMemberAgentLoader(workspace=tmp_path)
        settings = loader.load("web-search")

        assert settings.agent_name == "web-search"
        assert settings.agent_type == "web_search"
        assert "gemini-flash-lite-latest" in settings.model

    def test_load_code_exec_agent_success(self, tmp_path: Path) -> None:
        """Test successful loading of code-exec agent."""
        loader = BundledMemberAgentLoader(workspace=tmp_path)
        settings = loader.load("code-exec")

        assert settings.agent_name == "code-exec"
        assert settings.agent_type == "code_execution"
        assert "claude-haiku-5-5" in settings.model

    def test_load_invalid_agent_name_error(self, tmp_path: Path) -> None:
        """Test error for invalid agent name."""
        loader = BundledMemberAgentLoader(workspace=tmp_path)

        with pytest.raises(BundledMemberAgentError) as exc_info:
            loader.load("invalid-agent")  # type: ignore[arg-type]

        assert "Unknown member agent 'invalid-agent'" in str(exc_info.value)
        assert "Available agents:" in str(exc_info.value)

    def test_list_available_agents(self) -> None:
        """Test listing all available bundled member agents."""
        loader = BundledMemberAgentLoader()
        agents = loader.list_available()

        assert set(agents) == {"plain", "web-search", "code-exec"}


class TestBundledAgentSamplingSettings:
    """同梱エージェントの TOML に、モデルが受け付けないサンプリング設定を残さない。"""

    def test_claude_agents_do_not_set_temperature(self) -> None:
        """Claude 5.5 系は temperature を無視して警告を出すため、同梱設定では指定しない。"""
        import tomllib

        import mixseek.config.agents as bundled_agents

        agents_dir = Path(next(iter(bundled_agents.__path__)))
        claude_agents = {}
        for toml_file in sorted(agents_dir.glob("*.toml")):
            agent = tomllib.loads(toml_file.read_text(encoding="utf-8"))["agent"]
            if agent["model"].startswith("anthropic:"):
                claude_agents[toml_file.name] = agent

        assert set(claude_agents) == {"code-exec.toml", "web-fetch.toml"}
        for name, agent in claude_agents.items():
            assert "temperature" not in agent, name

"""The ui command forwards ApplicationConfiguration.mouse to JiraApp.run."""

from click.testing import CliRunner
import pytest

from jiratui.cli import cli
from jiratui.config import ApplicationConfiguration

_MINIMAL_CONFIG = """\
jira_api_username: bart
jira_api_token: '12345'
jira_api_base_url: https://example.atlassian.net
"""


@pytest.fixture
def config_file(tmp_path, monkeypatch):
    path = tmp_path / 'config.yaml'
    path.write_text(_MINIMAL_CONFIG)
    monkeypatch.setenv('JIRA_TUI_CONFIG_FILE', str(path))
    monkeypatch.delenv('MOUSE', raising=False)
    return path


@pytest.fixture
def run_calls(monkeypatch):
    calls: list[dict] = []

    class FakeJiraApp:
        def __init__(self, settings, **kwargs):
            self.settings = settings

        def run(self, **kwargs):
            calls.append(kwargs)

    monkeypatch.setattr('jiratui.cli.JiraApp', FakeJiraApp)
    return calls


def test_ui_run_enables_mouse_by_default(config_file, run_calls):
    result = CliRunner().invoke(cli, ['ui'])

    assert result.exit_code == 0, (result.output, result.exception)
    assert run_calls == [{'mouse': True}]


def test_ui_run_disables_mouse_when_env_is_false(config_file, run_calls, monkeypatch):
    monkeypatch.setenv('MOUSE', 'false')

    result = CliRunner().invoke(cli, ['ui'])

    assert result.exit_code == 0, (result.output, result.exception)
    assert run_calls == [{'mouse': False}]


def test_ui_run_disables_mouse_when_config_field_is_false(config_file, run_calls):
    config_file.write_text(_MINIMAL_CONFIG + 'mouse: false\n')

    result = CliRunner().invoke(cli, ['ui'])

    assert result.exit_code == 0, (result.output, result.exception)
    assert run_calls == [{'mouse': False}]


def test_application_configuration_mouse_field(config_file):
    field = ApplicationConfiguration.model_fields['mouse']
    assert field.annotation is bool
    assert field.default is True

    disabled = ApplicationConfiguration(mouse=False)  # type: ignore[call-arg]
    assert disabled.mouse is False

    default = ApplicationConfiguration()  # type: ignore[call-arg]
    assert default.mouse is True

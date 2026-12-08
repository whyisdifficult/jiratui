import logging
import os
from pathlib import Path
import sys

from pythonjsonlogger.json import JsonFormatter
from textual.app import App, InvalidThemeError
from textual.binding import Binding

from jiratui.actions.constants import SupportedActions
from jiratui.actions.keys import get_application_key_bindings
from jiratui.api_controller.controller import APIController, APIControllerResponse
from jiratui.config import CONFIGURATION, ApplicationConfiguration
from jiratui.constants import LOGGER_NAME
from jiratui.models import JiraServerInfo
from jiratui.utils.history import HistoryEntry, HistoryManager
from jiratui.utils.logging import JiraTUILogger
from jiratui.utils.session import ApplicationSession
from jiratui.utils.ui_actions import Actionable, UIAction
from jiratui.widgets.screen import MainScreen
from jiratui.widgets.screens.config import ConfigFileScreen
from jiratui.widgets.screens.quit import QuitScreen
from jiratui.widgets.screens.server import ServerInfoScreen


class JiraApp(Actionable, App, inherit_bindings=False):  # type:ignore[call-arg]
    """Implements the application."""

    CSS_PATH = 'css/jt.tcss'
    """The path to the file with the TCSS (Textual CSS) definitions."""
    TITLE = 'JiraTUI'
    DEFAULT_THEME = 'textual-dark'

    ACTIONS: list[UIAction] = []
    # set up the key-bindings based on the configuration selected by the user
    key_bindings: dict[str, dict] = get_application_key_bindings()
    for supported_action_id in [
        SupportedActions.HELP,
        SupportedActions.SERVER_INFO,
        SupportedActions.CONFIG_INFO,
    ]:
        data = key_bindings.get(supported_action_id.value, {})
        ACTIONS.append(
            UIAction(
                action=supported_action_id.value,
                keys=data.get('keys', []),
                show=data.get('show', False),
                description=data.get('description'),
                tooltip=data.get('tooltip', ''),
            )
        )

    BINDINGS = [  # type:ignore[assignment]
        Binding(
            key='ctrl+q,q',
            action='quit',
            description='\U000023fb',
            key_display='^q',
            tooltip='Quit',
            show=True,
        )
    ] + [
        Binding(
            key=action.keys[0],
            action=action.action,
            show=action.show,
            description=action.description or '',
            tooltip=action.tooltip,
        )
        for action in ACTIONS
        if isinstance(action.action, str)
    ]

    def __init__(
        self,
        settings: ApplicationConfiguration,
        project_key: str | None = None,
        user_account_id: str | None = None,
        jql_expression_id: int | None = None,
        work_item_key: str | None = None,
        user_theme: str | None = None,
        focus_item_on_startup: int | None = None,
    ):
        """Initializes the application.

        Args:
            settings: the settings for the application.
            project_key: the initial project key to set the selection in the project's dropdown.
            user_account_id: the initial assignee to set the selection in the assignee's dropdown.
            jql_expression_id: the ID of a JQL expression defined in the config file to use as the default expression
            for searching work items when the user does not select any criteria in the UI.
            work_item_key: a work item key to set the work item widget.
            user_theme: the name of a Textual theme to use as the theme of the app. If this value is provided it will
            override the value set in the config variable `theme`.
            focus_item_on_startup: the position of the work item to focus and open on startup. Requires search_on_startup to be enabled.
        """

        super().__init__()
        self.config = settings
        CONFIGURATION.set(settings)

        # set the session object
        self.__session = ApplicationSession()

        self.api = APIController()  # required so screens can have access to the API

        self.initial_project_key: str | None = None
        selected_project_key = project_key or CONFIGURATION.get().default_project_key_or_id or None
        if selected_project_key and (cleaned_selected_project_key := selected_project_key.strip()):
            self.initial_project_key = cleaned_selected_project_key

        self.initial_work_item_key: str | None = None
        if work_item_key and (cleaned_work_item_key := work_item_key.strip()):
            self.initial_work_item_key = cleaned_work_item_key

        self.initial_user_account_id: str | None = None
        selected_assignee_account_id = (
            user_account_id or CONFIGURATION.get().jira_account_id or None
        )
        if selected_assignee_account_id and (
            cleaned_selected_assignee_account_id := selected_assignee_account_id.strip()
        ):
            self.initial_user_account_id = cleaned_selected_assignee_account_id

        self.initial_jql_expression_id: int | None = (
            int(jql_expression_id) if jql_expression_id is not None else None
        )

        self.focus_item_on_startup: int | None = focus_item_on_startup
        self.server_info: JiraServerInfo | None = None
        self._setup_logging()
        self.logger = JiraTUILogger(
            logging.getLogger(LOGGER_NAME), CONFIGURATION.get().enable_logging
        )
        self._setup_theme(user_theme)
        self._recent_history_manager = HistoryManager()

    @property
    def recent_history_manager(self) -> HistoryManager:
        return self._recent_history_manager

    def _setup_theme(self, user_theme: str | None = None) -> None:
        if input_theme := (user_theme or CONFIGURATION.get().theme):
            try:
                self.theme = input_theme
            except InvalidThemeError:
                self.logger.warning(
                    f'Unknown theme {input_theme}. Using the default theme: {self.DEFAULT_THEME}'
                )
                self.theme = self.DEFAULT_THEME
        else:
            self.theme = self.DEFAULT_THEME

    @property
    def session(self) -> ApplicationSession:
        return self.__session

    async def on_mount(self) -> None:
        self._set_application_title()
        await self.push_screen(
            MainScreen(
                self.api,
                self.initial_project_key,
                self.initial_user_account_id,
                self.initial_jql_expression_id,
                self.initial_work_item_key,
                self.focus_item_on_startup,
            )
        )

    def on_unmount(self) -> None:
        self.__session.clear()

    # Actions

    async def action_help(self) -> None:
        from jiratui.widgets.screens.help import HelpScreen

        # get the widget that is currently focused
        focused = self.focused

        def restore_focus(response) -> None:
            if focused:
                # re-focus the widget that was focused before the action
                self.screen.set_focus(focused)

        self.set_focus(None)
        anchor = None
        if hasattr(focused, 'help_anchor'):
            anchor = focused.help_anchor
        await self.push_screen(HelpScreen(anchor), restore_focus)

    async def action_server_info(self) -> None:
        """Handles the event to show the information of the Jira server instance."""
        await self.push_screen(ServerInfoScreen(server_info=self.server_info))

    async def action_config_info(self) -> None:
        """Handles the event to show the config file"""
        await self.push_screen(ConfigFileScreen())

    async def action_quit(self) -> None:
        """Handles the event to quit the application."""
        if CONFIGURATION.get().confirm_before_quit:
            await self.push_screen(QuitScreen())
        else:
            await self.api.api.client.close_async_client()
            await self.api.api.async_http_client.close_async_client()
            self.app.exit()

    async def _set_application_title_using_server_info(self) -> None:
        response_server_info: APIControllerResponse = await self.api.server_info()
        if (
            response_server_info.success
            and response_server_info.result
            and response_server_info.result.base_url_or_server_title
        ):
            self.server_info = response_server_info.result
            self.title = f'{self.title} - {self.server_info.base_url_or_server_title}'  # type:ignore[has-type]

    def add_to_recent_history(self, entry: HistoryEntry) -> None:
        self.recent_history_manager.add_work_item(entry)

    def _set_application_title(self) -> None:
        config = CONFIGURATION.get()

        # Check if tui_custom_title is defined
        if config.tui_custom_title is not None:
            # If tui_custom_title is an empty string, don't render title at all
            if config.tui_custom_title == '':
                self.title = ''
                return
            # If tui_custom_title has a value, use it
            elif config.tui_custom_title.strip():
                self.title = config.tui_custom_title.strip()
        # Fall back to tui_title if tui_custom_title is not set
        elif (custom_title := config.tui_title) and custom_title.strip():
            self.title = custom_title.strip()

        # Append Jira server title if configured
        if config.tui_title_include_jira_server_title and self.title:
            if self.server_info:
                self.title = f'{self.title} - {self.server_info.base_url_or_server_title}'
            else:
                self.run_worker(self._set_application_title_using_server_info())

    def _setup_logging(self) -> None:
        log_level = CONFIGURATION.get().log_level or logging.WARNING
        base_logger = logging.getLogger(LOGGER_NAME)
        base_logger.setLevel(log_level)

        log_file = None
        if jira_tui_log_file := os.getenv('JIRA_TUI_LOG_FILE'):
            log_file = Path(jira_tui_log_file).resolve()
        elif config_log_file := CONFIGURATION.get().log_file:
            log_file = Path(str(config_log_file)).resolve()

        handlers = []

        if log_file:
            try:
                fh = logging.FileHandler(log_file)
            except Exception:
                pass
            else:
                fh.setLevel(log_level)
                fh.setFormatter(
                    JsonFormatter(
                        '%(asctime)s %(levelname)s %(message)s %(lineno)s %(module)s %(pathname)s '
                    )
                )
                handlers.append(fh)

        logging.basicConfig(level=log_level, handlers=handlers)


if __name__ == '__main__':
    try:
        config = ApplicationConfiguration()  # type: ignore[call-arg] # noqa
        JiraApp(config).run(mouse=config.mouse)
    except Exception as e:
        sys.exit(str(e))

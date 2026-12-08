import asyncio
from datetime import datetime
import json
import os
from pathlib import Path
import subprocess
import sys

import click
from pydantic import ValidationError
from rich.console import Console
from textual.theme import BUILTIN_THEMES

from jiratui.app import JiraApp
from jiratui.commands.handler import CommandHandler
from jiratui.commands.render import (
    CLIExceptionRenderer,
    CreateMetadataRenderer,
    JiraIssueCommentRenderer,
    JiraIssueCommentsRenderer,
    JiraIssueCommentTextRenderer,
    JiraIssueMetadataRenderer,
    JiraIssueSearchRenderer,
    JiraUserGroupRenderer,
    JiraUserRenderer,
    ThemesRenderer,
)
from jiratui.config import ApplicationConfiguration
from jiratui.configuration_app import JiraTUIConfigurationApp
from jiratui.exceptions import CLIException
from jiratui.files import get_config_file
from jiratui.models import JiraUserGroup


@click.group()
def cli():
    pass


@cli.group(help='Use it to add, list or delete comments associated to work items.')
def comments():
    pass


@cli.group(help='Use it to search, update or delete work items.')
def issues():
    pass


@cli.group(help='Use it to manage information related to projects.')
def projects():
    pass


@cli.group(help='Use it to search users and user groups.')
def users():
    pass


@cli.group(help='Use it to manage the configuration file.')
def configure():
    pass


@cli.command('version', help='Shows the version of the tool.')
def version():
    from importlib.metadata import version

    Console().print(version('jiratui'))


@cli.command(
    'themes', help='List the available built-in themes. Using a theme: jiratui ui --theme <NAME>'
)
def themes():
    console = Console()
    console.print('Available built-in themes\n')
    renderer = ThemesRenderer()
    renderer.render(console, list(BUILTIN_THEMES.keys()))


# -- CONFIGURATION --


@cli.command('config', help='Shows the location of the configuration file.')
def config():
    console = Console()
    if jira_tui_config_file := os.getenv('JIRA_TUI_CONFIG_FILE'):
        conf_file = Path(jira_tui_config_file).resolve()
        console.print(f'Using JIRA_TUI_CONFIG_FILE: {conf_file}')
    else:
        conf_file = get_config_file()
        console.print(f'Using: {conf_file}')


@configure.command('create', help='Generates the configuration file.')
@click.option(
    '--output-file',
    '-o',
    type=str,
    help='The path to the file where the configuration will be saved.',
)
def configure_create(output_file: str | None = None) -> None:
    """Launches the configuration management tool.

    Args:
        output_file: the file to save the configuration.

    Returns:
        None
    """

    JiraTUIConfigurationApp(output_file=output_file).run()


# -- WORK ITEMS --


@issues.command('search')
@click.option(
    '--project-key', '-p', type=str, help='A case-sensitive key that identifies a project.'
)
@click.option('--key', '-k', type=str, help='A case-sensitive key that identifies a work item.')
@click.option(
    '--assignee-account-id', '-u', type=str, help='The account ID of a user to filter work items.'
)
@click.option(
    '--limit',
    '-l',
    type=int,
    help='The number of work items to return. Default is 50.',
)
@click.option(
    '--created-from',
    type=click.DateTime(['%Y-%m-%d']),
    help='Searches issues created from this date forward (inclusive). Expects YYYY-MM-DD',
)
@click.option(
    '--created-until',
    type=click.DateTime(['%Y-%m-%d']),
    help='Searches issues created until this date (inclusive). Expects YYYY-MM-DD',
)
def search_issues(
    project_key: str,
    key: str | None = None,
    assignee_account_id: str | None = None,
    limit: int | None = None,
    created_from: datetime | None = None,
    created_until: datetime | None = None,
) -> None:
    """Searches work items.

    Args:
        project_key: searches work items in the project/space identified by this (case-sensitive) key.
        key: searches a single work item identified by this (case-sensitive) key.
        assignee_account_id: searches work items assigned to the user identified by this id.
        limit: searches a maximum of this number of work items. Default is 50.
        created_from: searches work items created from this date (inclusive). Expects YYYY-MM-DD.
        created_until: searches work items created until this date (inclusive). Expects YYYY-MM-DD.

    Returns:
        None
    """

    if not project_key and not key:
        raise click.BadParameter(
            'One of --project-key (-p) or --key (-k) must be provided',
        )

    console = Console()
    handler = CommandHandler()

    if key:
        with console.status('Fetching work item...'):
            try:
                response = handler.get_issue(
                    key=key.strip(),
                    fields=[
                        'id',
                        'key',
                        'status',
                        'summary',
                        'created',
                        'updated',
                        'reporter',
                        'issuetype',
                        'assignee',
                    ],
                )
            except CLIException as e:
                console.print(str(e))
                renderer = CLIExceptionRenderer()
                renderer.render(console, e.get_extra_details())
            except Exception as e:
                console.print(f'An unknown error occurred while fetching the work item: {str(e)}')
            else:
                render = JiraIssueSearchRenderer()
                render.render(console, response)
            return

    with console.status('Searching work items...'):
        try:
            response = handler.search_issues(
                project_key=project_key,
                assignee_account_id=assignee_account_id,
                limit=limit,
                created_from=created_from.date() if created_from else None,
                created_until=created_until.date() if created_until else None,
            )
        except CLIException as e:
            console.print(str(e))
            renderer = CLIExceptionRenderer()
            renderer.render(console, e.get_extra_details())
        except Exception as e:
            console.print(f'An unknown error occurred while searching for work items: {str(e)}')
        else:
            render = JiraIssueSearchRenderer()
            render.render(console, response)


@issues.command('metadata')
@click.argument('work-item-key')
@click.option(
    '--field-id',
    type=str,
    help='The ID of a field related to the work item whose metadata for editing we want to retrieve.',
)
def issue_metadata(work_item_key: str, field_id: str | None = None) -> None:
    """Retrieves metadata of the work item.

    Args:
        work_item_key: the case-sensitive key that identifies the work item.
        field_id: the ID of a field related to the work item whose metadata we want to retrieve.

    Returns:
        None
    """

    console = Console()
    handler = CommandHandler()
    with console.status('Fetching metadata for the selected work item...'):
        try:
            metadata: dict = asyncio.run(handler.get_metadata(work_item_key, field_id=field_id))
        except CLIException as e:
            console.print(str(e))
        else:
            render = JiraIssueMetadataRenderer()
            render.render(console, metadata, issue_key=work_item_key)


@issues.command('update')
@click.argument('work-item-key')
@click.argument('work-item-key')
@click.option('--summary', '-s', help='Text to set as the summary (aka. title) of the work item.')
@click.option(
    '--assignee-account-id',
    '-u',
    help='The account ID of the user to whom the work item will be assigned. Pass -u "" or -u null to unassign the work item.',
)
@click.option(
    '--due-date',
    '-d',
    type=click.DateTime(['%Y-%m-%d']),
    help='Update the due date of an issue. Expects YYYY-MM-DD',
)
@click.option(
    '--meta',
    is_flag=True,
    type=bool,
    default=False,
    help='Shows (edit) metadata for an issue. This is useful for updates.',
)
@click.option(
    '--status-id',
    '-t',
    type=int,
    help='The ID of the status to set for the work item. Use --meta for more details.',
)
@click.option(
    '--priority-id',
    '-p',
    type=int,
    help='The ID of the priority to set for the work item. Use --meta for more details.',
)
def update_issue(
    work_item_key: str,
    summary: str | None = None,
    assignee_account_id: str | None = None,
    due_date: datetime | None = None,
    meta: bool | None = None,
    status_id: int | None = None,
    priority_id: int | None = None,
) -> None:
    """Updates (some) fields of the work item identified by WORK_ITEM_KEY.

    Args:
        work_item_key: the case-sensitive key that identifies the work item we want to update.
        summary: the summary to set up.
        assignee_account_id: the account ID of the user to whom the work item will be assigned.
        due_date: the due date of an issue. Expects YYYY-MM-DD.
        meta: if True then the command shows (edit) metadata for an issue.
        status_id: the ID of the status to set for the work item.
        priority_id: the ID of the priority to set for the work item.

    Returns:
        None
    """

    console = Console()
    handler = CommandHandler()

    if meta:
        try:
            metadata: dict = asyncio.run(handler.get_metadata(work_item_key))
        except CLIException as e:
            console.print(str(e))
            renderer = CLIExceptionRenderer()
            renderer.render(console, e.get_extra_details())
        except Exception as e:
            console.print(
                f'An unknown error occurred while retrieving metadata for the given work item: {str(e)}'
            )
        else:
            render = JiraIssueMetadataRenderer()
            render.render(console, metadata, issue_key=work_item_key)
        return

    if not any([summary, due_date, status_id, priority_id]) and assignee_account_id is None:
        raise click.BadParameter(
            'One of --summary, --due-date, --status-id, --priority-id, --assignee-account-id must be provided',
        )

    if summary is not None:
        summary = summary.strip()
        if not summary:
            raise click.BadParameter('summary can not be empty')

    if status_id:
        with console.status('Trying to update the status of the work item...'):
            try:
                result: bool = asyncio.run(handler.update_issue_status(work_item_key, status_id))
            except CLIException as e:
                console.print(str(e))
                renderer = CLIExceptionRenderer()
                renderer.render(console, e.get_extra_details())
            except Exception as e:
                console.print(
                    f'An unknown error occurred when trying to update the status of the work item: {str(e)}'
                )
            else:
                if result:
                    console.print('The status of the work item was updated successfully.')
                else:
                    console.print('Failed to update the status of the work item.')

    if summary or assignee_account_id or priority_id or due_date:
        with console.status('Trying to update the details of the work item...'):
            try:
                result = asyncio.run(
                    handler.update_issue(
                        work_item_key,
                        summary=summary,
                        assignee_account_id=assignee_account_id,
                        due_date=due_date.date() if due_date else None,
                        priority_id=priority_id,
                    ),
                )
            except CLIException as e:
                console.print(str(e))
                renderer = CLIExceptionRenderer()
                renderer.render(console, e.get_extra_details())
            except Exception as e:
                console.print(f'Unable to update the selected work item. {str(e)}')
            else:
                if result:
                    console.print('Work item updated successfully.')
                else:
                    console.print('Work item not updated.')


@issues.command(
    'clone',
    help='Clones a work item using basic fields (summary, project, priority, description, type, due date, assignee, reporter and parent)',
)
@click.argument('work-item-key')
@click.option(
    '--summary',
    '-s',
    help='The summary (aka. title) of the new work item. Defaults to: (clone) <source-item-summary>',
)
@click.option(
    '--clone-status',
    type=bool,
    default=False,
    is_flag=True,
    help='When True the new item will have the same status as the source item. The default is False.',
)
def clone_work_item(
    work_item_key: str,
    summary: str | None = None,
    clone_status: bool = False,
) -> None:
    """Clones a work item.

    Args:
        work_item_key: the key of the item we want to clone.
        summary: the summary (aka. title) of the new work item. Defaults to: "(clone) <source-item-summary>"
        clone_status: when True the new item will have the same status as the source item. The default is False.

    Returns:
        None
    """

    console = Console()
    handler = CommandHandler()
    with console.status(f'Cloning work item with key {work_item_key}...'):
        try:
            cloned_item_result: dict = asyncio.run(
                handler.clone_work_item(work_item_key, summary, clone_status)
            )
        except CLIException as e:
            console.print(str(e))
            renderer = CLIExceptionRenderer()
            renderer.render(console, e.get_extra_details())
        except Exception as e:
            console.print(f'Unable to clone the selected work item. {str(e)}')
        else:
            console.print(
                f'Work item cloned successfully. New item key: {cloned_item_result.get("key")}'
            )
            status_cloned = 'status,' if clone_status else ''
            console.print(
                f'Cloned fields: summary, project, priority, {status_cloned} description, type, due date, assignee, reporter and parent.'
            )
            render = JiraIssueSearchRenderer()
            render.render(console, cloned_item_result['work_item'])


@issues.command('delete')
@click.argument('work-item-key')
def delete_work_item(work_item_key: str) -> None:
    """Deletes a work item.

    Args:
        work_item_key: the key of the item to delete.

    Returns:
        None
    """

    console = Console()
    handler = CommandHandler()
    with console.status(f'Deleting work item with key {work_item_key}...'):
        try:
            asyncio.run(handler.delete_work_item(work_item_key))
        except CLIException as e:
            console.print(str(e))
            renderer = CLIExceptionRenderer()
            renderer.render(console, e.get_extra_details())
        except Exception as e:
            console.print(f'Unable to delete the selected work item. {str(e)}', style='bold red')
        else:
            console.print('Work item deleted successfully.', style='bold green')


@issues.command('new')
@click.option(
    '--project-key', '-p', type=str, help='A case-sensitive key that identifies a project.'
)
@click.option('--summary', '-s', type=str, help='A case-sensitive key that identifies a project.')
@click.option(
    '--work_item_type', '-t', type=str, help='A case-sensitive key that identifies a project.'
)
@click.option(
    '--with-status',
    is_flag=True,
    default=False,
    help='Allows you to set the status of the new item.',
)
def create_work_item(
    project_key: str | None = None,
    summary: str | None = None,
    work_item_type: str | None = None,
    with_status: bool = False,
) -> None:
    """Creates a new work item.

    Args:
        project_key: the key of the Jira projetc/space to which the work item belongs. If missing, the application will
        prompt the user to enter it.
        summary: a short summary of the work item. If missing, the application will prompt the user to enter it.
        work_item_type: the type of work item to create. If missing, the application will prompt the user to enter it.
        with_status: if True then the user will be prompted for the status of the new item.

    Returns:
        None
    """

    console = Console()
    handler = CommandHandler()
    try:
        response: dict = asyncio.run(
            handler.create_work_item(project_key, work_item_type, summary, with_status)
        )
    except CLIException as e:
        console.print(str(e), style='bold red')
    else:
        status_transitioned: bool | None = response.get('status_transitioned')
        if status_transitioned is None:
            console.print(
                f'Work item with key {response.get("key", "")} created', style='bold green'
            )
        elif status_transitioned:
            console.print(
                f'Work item with key {response.get("key", "")} created and transitioned to the selected status',
                style='bold green',
            )
        else:
            console.print(
                f'Work item with key {response.get("key", "")} created', style='bold green'
            )
            console.print('Failed to change the status', style='bold red')
        console.print(f'View it with: jiratui issues search -k {response.get("key", "")}')


# -- PROJECTS --


@projects.command('metadata')
@click.argument('project-key')
@click.argument('work-item-type-id')
@click.option(
    '--save-as',
    '-s',
    type=str,
    help='An optional filename to export the JSON result.',
)
def create_metadata(project_key: str, work_item_type_id: str, save_as: str | None = None) -> None:
    """Retrieves create-metadata for the requested project key and type of work item.

    Args:
        project_key: case-sensitive key that identifies a project in your organization.
        work_item_type_id: the id that identifies a type of work item in the project.
        save_as: an optional filename to export the JSON result.
    """

    console = Console()
    handler = CommandHandler()
    with console.status(
        'Fetching create-metadata for the selected project and type of work item...'
    ):
        try:
            response: dict = asyncio.run(
                handler.get_create_metadata(project_key, work_item_type_id)
            )
        except CLIException as e:
            console.print(str(e))
        else:
            render = CreateMetadataRenderer()
            render.render(
                console, response, project_key=project_key, work_item_type_id=work_item_type_id
            )
            if save_as:
                with open(save_as, 'w') as f:
                    f.write(json.dumps({'fields': response.get('metadata', {}).get('fields', [])}))


# -- COMMENTS --


@comments.command('add')
@click.argument('work-item-key')
@click.argument('message')
def add_comment(message: str, work_item_key: str) -> None:
    """Adds a comment to the work item identified by WORK_ITEM_KEY.

    Args:
        work_item_key: is the case-sensitive key that identifies the work item.
        message: is the message of the comment.
    """

    console = Console()
    handler = CommandHandler()
    with console.status('Trying to add the comment to the issue...'):
        try:
            response = handler.add_comment(work_item_key, message)
        except CLIException as e:
            console.print(str(e))
            renderer = CLIExceptionRenderer()
            renderer.render(console, e.get_extra_details())
        else:
            render = JiraIssueCommentRenderer()
            render.render(console, response, issue_key=work_item_key)


@comments.command('list')
@click.argument('work-item-key')
@click.option(
    '--page',
    '-p',
    default=1,
    type=int,
    help='The page number we want to retrieve. The max number of items per page is 10',
)
@click.option('--comment-id', '-c', default=None, help='The ID of a comment')
def list_comments(work_item_key: str, page: int = 1, comment_id: str | None = None) -> None:
    """Lists the comments of the work item identified by WORK_ITEM_KEY.

    Args:
        work_item_key: is the case-sensitive key that identifies the work item.
        page: is the page number we want to retrieve. The max number of items per page is 10.
        comment_id: if provided then only the comment with this Id will be retrieved.
    """

    console = Console()
    handler = CommandHandler()
    with console.status('Fetching comments for the issue...'):
        try:
            response = handler.get_comments(work_item_key, comment_id, page=page)
        except CLIException as e:
            console.print(str(e))
            renderer = CLIExceptionRenderer()
            renderer.render(console, e.get_extra_details())
        else:
            render = JiraIssueCommentsRenderer()
            render.render(console, response, issue_key=work_item_key)


@comments.command('show')
@click.argument('work-item-key')
@click.argument('comment-id')
def show_comment(work_item_key: str, comment_id: str) -> None:
    """Shows the text of a comment of the work item identified by WORK_ITEM_KEY.

    Args:
        work_item_key: is the case-sensitive key that identifies the work item.
        comment_id: the id of the comment whose text we want to view.
    """

    console = Console()
    handler = CommandHandler()
    with console.status('Fetching comment...'):
        try:
            comment = handler.get_comment(work_item_key, comment_id)
        except CLIException as e:
            console.print(str(e))
            renderer = CLIExceptionRenderer()
            renderer.render(console, e.get_extra_details())
        else:
            render = JiraIssueCommentTextRenderer()
            render.render(console, comment, issue_key=work_item_key)


@comments.command('delete')
@click.argument('work-item-key')
@click.argument('comment-id')
def delete_comment(work_item_key: str, comment_id: str) -> None:
    """Deletes the comment with id COMMENT_ID of the work item identified by WORK_ITEM_KEY.

    Args:
        work_item_key: is the case-sensitive key that identifies the work item.
        comment_id: the id of the comment whose text we want to view.
    """

    console = Console()
    handler = CommandHandler()
    with console.status('Trying to delete the comment...'):
        try:
            handler.delete_comment(work_item_key, comment_id)
            console.print('Comment deleted successfully.')
        except CLIException as e:
            console.print(str(e))
            renderer = CLIExceptionRenderer()
            renderer.render(console, e.get_extra_details())


# -- APPLICATION --


@cli.command('completions', help='Generate shell completion script.')
@click.argument('shell', type=click.Choice(['bash', 'zsh', 'fish']))
def completions(shell):
    """Generate shell completion script for the specified shell (bash, zsh, fish)."""

    console = Console()
    env = os.environ.copy()
    env['_JIRATUI_COMPLETE'] = f'{shell}_source'
    try:
        result = subprocess.run(
            ['jiratui'], env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True
        )
        if result.returncode != 0:
            console.print(f'Error generating completions: {result.stderr}')
            sys.exit(result.returncode)
        console.print(result.stdout)
    except Exception as e:
        console.print(f'Failed to generate completions: {str(e)}')
        sys.exit(1)


@cli.command('ui')
@click.option('--project-key', '-p', default=None, help='A case-sensitive Jira project key.')
@click.option('--work-item-key', '-w', default=None, help='A case-sensitive work item key.')
@click.option(
    '--assignee-account-id',
    '-u',
    default=None,
    help='A Jira user account ID. Typically this would be your Jira account ID so user-related dropdowns can pre-select your user',
)
@click.option(
    '--jql-expression-id',
    '-j',
    default=None,
    type=int,
    help='The ID of a JQL expression as defined in the config.',
)
@click.option('--theme', '-t', default=None, help='The name of the theme to use.')
@click.option(
    '--search-on-startup',
    is_flag=True,
    default=False,
    help='Trigger search automatically when the UI starts.',
)
@click.option(
    '--focus-item-on-startup',
    '-f',
    default=None,
    type=int,
    help='Focus and open the work item at the specified position on startup. Requires --search-on-startup.',
)
def ui(
    project_key: str | None = None,
    work_item_key: str | None = None,
    assignee_account_id: str | None = None,
    jql_expression_id: int | None = None,
    theme: str | None = None,
    search_on_startup: bool = False,
    focus_item_on_startup: int | None = None,
) -> None:
    """Launches the JiraTUI application.

    Args:
        project_key: if provided then the application will use this key to set up the project selection dropdown.
        work_item_key: if provided then the application will use this key to set up the work item filter.
        assignee_account_id: if provided then the application will use this id to set up the assignee filter.
        jql_expression_id: if provided the application wil set the JQL search filter with the JQL expression given by
        this id.
        theme: if provided then the application will use this theme.
        search_on_startup: if True then the application will run a search on start-up using the search filters.
        focus_item_on_startup: if provided then the application will focus on the work item at the specified position
        in the search results. This requires `search_on_startup`.

    Returns:
        None
    """

    console = Console()
    # check that the config file exists
    try:
        check_config_file()
    except FileNotFoundError as e:
        console.print(str(e))
        console.print('You can create a configuration file using: jiratui configure')
        sys.exit(1)

    if theme and theme not in BUILTIN_THEMES:
        console.print('The name of the theme you provided is not supported.')
        console.print('To see the list of supported themes run: jiratui themes')
        sys.exit(1)

    # Validate that --focus-item-on-startup requires --search-on-startup
    if focus_item_on_startup is not None:
        if not search_on_startup:
            console.print('--focus-item-on-startup requires --search-on-startup to be enabled.')
            sys.exit(1)
        if focus_item_on_startup < 1:
            console.print('--focus-item-on-startup must be a positive integer (1 or greater).')
            sys.exit(1)

    # get the configuration settings
    try:
        settings = ApplicationConfiguration()  # type: ignore[call-arg] # noqa
    except FileNotFoundError as e:
        # this should not happen because we check above
        console.print(e)
        console.print('You can create a configuration file using: jiratui configure')
        sys.exit(1)
    except ValidationError as e:
        console.print('Configuration validation error. Make sure your config file is correct.')
        for _e in e.errors():
            if location := _e.get('loc'):
                console.print(f'Configuration error at {location[0]}: {_e.get("msg")}')
            else:
                console.print(f'Configuration error: {_e.get("msg")}')
        sys.exit(1)
    else:
        # Only override config file value if CLI flag is explicitly set to True
        if search_on_startup:
            settings.search_on_startup = search_on_startup

    JiraApp(
        settings,
        project_key=project_key,
        user_account_id=assignee_account_id,
        jql_expression_id=jql_expression_id,
        work_item_key=work_item_key,
        user_theme=theme,
        focus_item_on_startup=focus_item_on_startup,
    ).run(mouse=settings.mouse)


def check_config_file() -> None:
    if jira_tui_config_file := os.getenv('JIRA_TUI_CONFIG_FILE'):
        conf_file: Path = Path(jira_tui_config_file).resolve()
    else:
        conf_file = get_config_file()
    if not conf_file.exists():
        raise FileNotFoundError(f'The configuration file does not exist: {conf_file}')


# -- USERS --


@users.command('search')
@click.argument('email_or_name')
def search_users(email_or_name: str) -> None:
    """Searches users by email or name. This is useful for getting the account ID of users.

    Args:
        email_or_name: is the email address or name to search users.
    """

    console = Console()
    handler = CommandHandler()
    with console.status('Searching Jira users...'):
        try:
            items = handler.users(email_or_name=email_or_name)
        except CLIException as e:
            console.print(str(e))
            renderer = CLIExceptionRenderer()
            renderer.render(console, e.get_extra_details())
        else:
            render = JiraUserRenderer()
            render.render(console, items)


@users.command('groups')
@click.option(
    '--group-ids',
    '-g',
    default=None,
    help='Retrieve the groups with these IDs. Accepts a comma-separated list of IDs.',
)
@click.option(
    '--group-names',
    '-n',
    default=None,
    help='Retrieve the groups with this name.  Accepts a comma-separated list of names.',
)
@click.option(
    '--page',
    '-p',
    type=int,
    default=1,
    help='The page number we want to retrieve. The max number of items per page is 25',
)
@click.option(
    '--group-id',
    default=None,
    help='Count the number of users in the group',
)
def search_users_groups(
    group_ids: str | None = None,
    group_names: str | None = None,
    group_id: str | None = None,
    page: int = 1,
) -> None:
    """Searches Jira users groups. Use it to find groups of users by name or ID.

    Args:
        group_ids:
        group_names:
        group_id:
        page:

    Returns:
        None
    """

    console = Console()
    handler = CommandHandler()
    if group_id:
        # fetch the number of users in the group
        with console.status('Counting Jira users in the group...'):
            try:
                result = handler.total_users_in_group(group_id=group_id)
            except CLIException as e:
                console.print(str(e))
                renderer = CLIExceptionRenderer()
                renderer.render(console, e.get_extra_details())
            else:
                console.print(f'Number of users in group with ID {group_id}: {result}')
        return

    with console.status('Searching Jira user groups...'):
        # find Jira users groups
        try:
            items: list[JiraUserGroup] = handler.search_user_groups(
                page=page,
                group_ids=[gid.strip() for gid in group_ids.split(',')] if group_ids else None,
                group_names=[gn.strip() for gn in group_names.split(',')] if group_names else None,
            )
        except CLIException as e:
            console.print(str(e))
            renderer = CLIExceptionRenderer()
            renderer.render(console, e.get_extra_details())
        else:
            render = JiraUserGroupRenderer()
            render.render(console, items)


def jiratuicli():
    cli()


if __name__ == '__main__':
    jiratuicli()

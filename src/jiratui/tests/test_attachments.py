from typing import Type, cast
from unittest.mock import AsyncMock, Mock, patch

import pytest
from textual.widgets import Markdown, Static, TextArea

from jiratui.api_controller.controller import APIControllerResponse
from jiratui.app import JiraApp
from jiratui.models import JiraIssue, JiraIssueSearchResponse
from jiratui.widgets.attachments.attachments import (
    AttachmentsDataTable,
    FileAttachmentWidget,
    ViewAttachmentScreen,
)
from jiratui.widgets.screen import MainScreen, WorkItemSearchResult


@patch('jiratui.widgets.screen.APIController.get_issue')
@patch('jiratui.widgets.screen.MainScreen._search_work_items')
@patch('jiratui.widgets.screen.MainScreen.fetch_statuses')
@patch('jiratui.widgets.screen.MainScreen.fetch_issue_types')
@patch('jiratui.widgets.screen.MainScreen.fetch_projects')
@pytest.mark.asyncio
async def test_focus_attachments_datatable(
    search_projects_mock: AsyncMock,
    fetch_issue_types_mock: AsyncMock,
    fetch_statuses_mock: AsyncMock,
    search_work_items_mock: AsyncMock,
    get_issue_mock: AsyncMock,
    jira_issues: list[JiraIssue],
    app,
):
    app.config.search_results_truncate_work_item_summary = 10
    app.config.search_results_style_work_item_status = False
    app.config.search_results_style_work_item_type = False
    app.config.search_results_per_page = 10
    app.config.show_issue_web_links = False
    app.config.search_on_startup = False
    get_issue_mock.return_value = APIControllerResponse(
        result=JiraIssueSearchResponse(issues=[jira_issues[1]])
    )
    async with app.run_test() as pilot:
        # GIVEN
        search_work_items_mock.return_value = WorkItemSearchResult(
            total=2,
            response=JiraIssueSearchResponse(
                issues=jira_issues, next_page_token=None, is_last=None
            ),
        )
        main_screen = cast('MainScreen', app.screen)  # type:ignore[name-defined] # noqa: F821
        # WHEN
        await pilot.press('ctrl+r')
        await pilot.press('down')
        await pilot.press('enter')
        await pilot.press('6')
        await pilot.press('tab')
        # THEN
        get_issue_mock.assert_called_once_with(issue_id_or_key='key-2')
        assert main_screen.issue_attachments_widget.issue_key == 'key-2'
        attachment_dt = main_screen.issue_attachments_widget.query_one(AttachmentsDataTable)
        assert attachment_dt.has_focus


@patch('jiratui.widgets.screen.APIController.get_issue')
@patch('jiratui.widgets.screen.MainScreen._search_work_items')
@patch('jiratui.widgets.screen.MainScreen.fetch_statuses')
@patch('jiratui.widgets.screen.MainScreen.fetch_issue_types')
@patch('jiratui.widgets.screen.MainScreen.fetch_projects')
@pytest.mark.asyncio
async def test_focus_attachments_datatable_highlight_file(
    search_projects_mock: AsyncMock,
    fetch_issue_types_mock: AsyncMock,
    fetch_statuses_mock: AsyncMock,
    search_work_items_mock: AsyncMock,
    get_issue_mock: AsyncMock,
    jira_issues: list[JiraIssue],
    app,
):
    app.config.search_results_truncate_work_item_summary = 10
    app.config.search_results_style_work_item_status = False
    app.config.search_results_style_work_item_type = False
    app.config.search_results_per_page = 10
    app.config.show_issue_web_links = False
    app.config.search_on_startup = False
    get_issue_mock.return_value = APIControllerResponse(
        result=JiraIssueSearchResponse(issues=[jira_issues[1]])
    )
    async with app.run_test() as pilot:
        # GIVEN
        search_work_items_mock.return_value = WorkItemSearchResult(
            total=2,
            response=JiraIssueSearchResponse(
                issues=jira_issues, next_page_token=None, is_last=None
            ),
        )
        main_screen = cast('MainScreen', app.screen)  # type:ignore[name-defined] # noqa: F821
        # WHEN
        await pilot.press('ctrl+r')
        await pilot.press('down')
        await pilot.press('enter')
        await pilot.press('6')
        await pilot.press('tab')
        # THEN
        get_issue_mock.assert_called_once_with(issue_id_or_key='key-2')
        assert main_screen.issue_attachments_widget.issue_key == 'key-2'
        attachment_dt = main_screen.issue_attachments_widget.query_one(AttachmentsDataTable)
        assert attachment_dt.has_focus
        assert attachment_dt._selected_attachment_file_name == 'file-one.csv'


@patch('jiratui.widgets.screen.APIController.get_attachment_content')
@patch('jiratui.widgets.screen.APIController.get_issue')
@patch('jiratui.widgets.screen.MainScreen._search_work_items')
@patch('jiratui.widgets.screen.MainScreen.fetch_statuses')
@patch('jiratui.widgets.screen.MainScreen.fetch_issue_types')
@patch('jiratui.widgets.screen.MainScreen.fetch_projects')
@pytest.mark.asyncio
async def test_attachment_download_fails(
    search_projects_mock: AsyncMock,
    fetch_issue_types_mock: AsyncMock,
    fetch_statuses_mock: AsyncMock,
    search_work_items_mock: AsyncMock,
    get_issue_mock: AsyncMock,
    get_attachment_content_mock: AsyncMock,
    jira_issues: list[JiraIssue],
    app,
):
    app.config.search_results_truncate_work_item_summary = 10
    app.config.search_results_style_work_item_status = False
    app.config.search_results_style_work_item_type = False
    app.config.search_results_per_page = 10
    app.config.show_issue_web_links = False
    app.config.search_on_startup = False
    get_issue_mock.return_value = APIControllerResponse(
        result=JiraIssueSearchResponse(issues=[jira_issues[1]])
    )
    get_attachment_content_mock.return_value = APIControllerResponse(success=False)
    async with app.run_test() as pilot:
        # GIVEN
        search_work_items_mock.return_value = WorkItemSearchResult(
            total=2,
            response=JiraIssueSearchResponse(
                issues=jira_issues, next_page_token=None, is_last=None
            ),
        )
        main_screen = cast('MainScreen', app.screen)  # type:ignore[name-defined] # noqa: F821
        # WHEN
        await pilot.press('ctrl+r')
        await pilot.press('down')
        await pilot.press('enter')
        await pilot.press('6')
        await pilot.press('tab')
        await pilot.press('enter')
        # THEN
        get_issue_mock.assert_called_once_with(issue_id_or_key='key-2')
        assert main_screen.issue_attachments_widget.issue_key == 'key-2'
        attachment_dt = main_screen.issue_attachments_widget.query_one(AttachmentsDataTable)
        assert attachment_dt.has_focus
        assert attachment_dt._selected_attachment_file_name == 'file-one.csv'
        assert isinstance(app.screen, ViewAttachmentScreen)
        get_attachment_content_mock.assert_called_once_with('1')
        assert isinstance(app.screen.center_widget.children[0], Static)
        assert (
            app.screen.center_widget.children[0].content == 'Unable to download the attached file'
        )


@patch('jiratui.widgets.screen.APIController.get_attachment_content')
@patch('jiratui.widgets.screen.APIController.get_issue')
@patch('jiratui.widgets.screen.MainScreen._search_work_items')
@patch('jiratui.widgets.screen.MainScreen.fetch_statuses')
@patch('jiratui.widgets.screen.MainScreen.fetch_issue_types')
@patch('jiratui.widgets.screen.MainScreen.fetch_projects')
@pytest.mark.asyncio
async def test_show_attachment(
    search_projects_mock: AsyncMock,
    fetch_issue_types_mock: AsyncMock,
    fetch_statuses_mock: AsyncMock,
    search_work_items_mock: AsyncMock,
    get_issue_mock: AsyncMock,
    get_attachment_content_mock: AsyncMock,
    jira_issues: list[JiraIssue],
    app,
):
    app.config.search_results_truncate_work_item_summary = 10
    app.config.search_results_style_work_item_status = False
    app.config.search_results_style_work_item_type = False
    app.config.search_results_per_page = 10
    app.config.show_issue_web_links = False
    app.config.search_on_startup = False
    get_issue_mock.return_value = APIControllerResponse(
        result=JiraIssueSearchResponse(issues=[jira_issues[1]])
    )
    get_attachment_content_mock.return_value = APIControllerResponse(result='csv content'.encode())
    async with app.run_test() as pilot:
        # GIVEN
        search_work_items_mock.return_value = WorkItemSearchResult(
            total=2,
            response=JiraIssueSearchResponse(
                issues=jira_issues, next_page_token=None, is_last=None
            ),
        )
        main_screen = cast('MainScreen', app.screen)  # type:ignore[name-defined] # noqa: F821
        # WHEN
        await pilot.press('ctrl+r')
        await pilot.press('down')
        await pilot.press('enter')
        await pilot.press('6')
        await pilot.press('tab')
        await pilot.press('enter')
        # THEN
        get_issue_mock.assert_called_once_with(issue_id_or_key='key-2')
        assert main_screen.issue_attachments_widget.issue_key == 'key-2'
        attachment_dt = main_screen.issue_attachments_widget.query_one(AttachmentsDataTable)
        assert attachment_dt.has_focus
        assert attachment_dt._selected_attachment_file_name == 'file-one.csv'
        assert isinstance(app.screen, ViewAttachmentScreen)
        get_attachment_content_mock.assert_called_once_with('1')
        assert isinstance(app.screen.center_widget.children[0], TextArea)
        assert app.screen.center_widget.children[0].text == 'csv content'
        assert app.screen.center_widget.children[0].language is None
        assert app.screen.center_widget.children[0].read_only is True


@patch('jiratui.widgets.screen.APIController.get_attachment_content')
@pytest.mark.asyncio
async def test_close_attachment_repaints_after_sixel(
    get_attachment_content_mock: AsyncMock,
    app,
):
    get_attachment_content_mock.return_value = APIControllerResponse(success=False)

    async with app.run_test() as pilot:
        main_screen = app.screen
        screen = ViewAttachmentScreen('1', 'image/png', 'image.png')
        await app.push_screen(screen)
        screen._rendered_sixel_image = True

        with (
            patch.object(app._driver, 'write') as driver_write_mock,
            patch.object(main_screen, 'refresh', wraps=main_screen.refresh) as refresh_mock,
        ):
            await pilot.press('escape')

        driver_write_mock.assert_called_once_with('\x1b[2J\x1b[H')
        refresh_mock.assert_any_call(repaint=True)


@patch('jiratui.widgets.screen.APIController.get_attachment_content')
@patch('jiratui.widgets.screen.APIController.get_issue')
@patch('jiratui.widgets.screen.MainScreen._search_work_items')
@patch('jiratui.widgets.screen.MainScreen.fetch_statuses')
@patch('jiratui.widgets.screen.MainScreen.fetch_issue_types')
@patch('jiratui.widgets.screen.MainScreen.fetch_projects')
@pytest.mark.asyncio
async def test_show_attachment_with_language(
    search_projects_mock: AsyncMock,
    fetch_issue_types_mock: AsyncMock,
    fetch_statuses_mock: AsyncMock,
    search_work_items_mock: AsyncMock,
    get_issue_mock: AsyncMock,
    get_attachment_content_mock: AsyncMock,
    jira_issues: list[JiraIssue],
    app,
):
    app.config.search_results_truncate_work_item_summary = 10
    app.config.search_results_style_work_item_status = False
    app.config.search_results_style_work_item_type = False
    app.config.search_results_per_page = 10
    app.config.show_issue_web_links = False
    app.config.search_on_startup = False
    get_issue_mock.return_value = APIControllerResponse(
        result=JiraIssueSearchResponse(issues=[jira_issues[1]])
    )
    get_attachment_content_mock.return_value = APIControllerResponse(
        result='<xml> content'.encode()
    )
    async with app.run_test() as pilot:
        # GIVEN
        search_work_items_mock.return_value = WorkItemSearchResult(
            total=2,
            response=JiraIssueSearchResponse(
                issues=jira_issues, next_page_token=None, is_last=None
            ),
        )
        main_screen = cast('MainScreen', app.screen)  # type:ignore[name-defined] # noqa: F821
        # WHEN
        await pilot.press('ctrl+r')
        await pilot.press('down')
        await pilot.press('enter')
        await pilot.press('6')
        await pilot.press('tab')
        await pilot.press('down')
        await pilot.press('down')
        await pilot.press('enter')
        # THEN
        get_issue_mock.assert_called_once_with(issue_id_or_key='key-2')
        assert main_screen.issue_attachments_widget.issue_key == 'key-2'
        attachment_dt = main_screen.issue_attachments_widget.query_one(AttachmentsDataTable)
        assert attachment_dt.has_focus
        assert attachment_dt._selected_attachment_file_name == 'file-three.xml'
        assert isinstance(app.screen, ViewAttachmentScreen)
        get_attachment_content_mock.assert_called_once_with('3')
        assert isinstance(app.screen.center_widget.children[0], TextArea)
        assert app.screen.center_widget.children[0].text == '<xml> content'
        assert app.screen.center_widget.children[0].language == 'xml'


@patch('jiratui.widgets.screen.APIController.get_attachment_content')
@patch('jiratui.widgets.screen.APIController.get_issue')
@patch('jiratui.widgets.screen.MainScreen._search_work_items')
@patch('jiratui.widgets.screen.MainScreen.fetch_statuses')
@patch('jiratui.widgets.screen.MainScreen.fetch_issue_types')
@patch('jiratui.widgets.screen.MainScreen.fetch_projects')
@pytest.mark.asyncio
async def test_show_attachment_with_unsupported_type(
    search_projects_mock: AsyncMock,
    fetch_issue_types_mock: AsyncMock,
    fetch_statuses_mock: AsyncMock,
    search_work_items_mock: AsyncMock,
    get_issue_mock: AsyncMock,
    get_attachment_content_mock: AsyncMock,
    jira_issues: list[JiraIssue],
    app,
):
    app.config.search_results_truncate_work_item_summary = 10
    app.config.search_results_style_work_item_status = False
    app.config.search_results_style_work_item_type = False
    app.config.search_results_per_page = 10
    app.config.show_issue_web_links = False
    app.config.search_on_startup = False
    get_issue_mock.return_value = APIControllerResponse(
        result=JiraIssueSearchResponse(issues=[jira_issues[1]])
    )
    get_attachment_content_mock.return_value = APIControllerResponse(result='csv content'.encode())
    async with app.run_test() as pilot:
        # GIVEN
        search_work_items_mock.return_value = WorkItemSearchResult(
            total=2,
            response=JiraIssueSearchResponse(
                issues=jira_issues, next_page_token=None, is_last=None
            ),
        )
        main_screen = cast('MainScreen', app.screen)  # type:ignore[name-defined] # noqa: F821
        # WHEN
        await pilot.press('ctrl+r')
        await pilot.press('down')
        await pilot.press('enter')
        await pilot.press('6')
        await pilot.press('tab')
        await pilot.press('down')
        await pilot.press('down')
        await pilot.press('down')
        await pilot.press('down')
        await pilot.press('enter')
        # THEN
        get_issue_mock.assert_called_once_with(issue_id_or_key='key-2')
        assert main_screen.issue_attachments_widget.issue_key == 'key-2'
        attachment_dt = main_screen.issue_attachments_widget.query_one(AttachmentsDataTable)
        assert attachment_dt.has_focus
        assert attachment_dt._selected_attachment_file_name == 'file-five.abc'
        assert isinstance(app.screen, MainScreen)


@patch.object(JiraApp, 'open_url')
@patch('jiratui.widgets.attachments.attachments.build_external_url_for_attachment')
@patch('jiratui.widgets.screen.APIController.get_attachment_content')
@patch('jiratui.widgets.screen.APIController.get_issue')
@patch('jiratui.widgets.screen.MainScreen._search_work_items')
@patch('jiratui.widgets.screen.MainScreen.fetch_statuses')
@patch('jiratui.widgets.screen.MainScreen.fetch_issue_types')
@patch('jiratui.widgets.screen.MainScreen.fetch_projects')
@pytest.mark.asyncio
async def test_open_attachment_in_browser_without_url(
    search_projects_mock: AsyncMock,
    fetch_issue_types_mock: AsyncMock,
    fetch_statuses_mock: AsyncMock,
    search_work_items_mock: AsyncMock,
    get_issue_mock: AsyncMock,
    get_attachment_content_mock: AsyncMock,
    build_external_url_for_attachment_mock: Mock,
    open_url_mock: Mock,
    jira_issues: list[JiraIssue],
    app,
):
    app.config.search_results_truncate_work_item_summary = 10
    app.config.search_results_style_work_item_status = False
    app.config.search_results_style_work_item_type = False
    app.config.search_results_per_page = 10
    app.config.show_issue_web_links = False
    app.config.search_on_startup = False
    get_issue_mock.return_value = APIControllerResponse(
        result=JiraIssueSearchResponse(issues=[jira_issues[1]])
    )
    get_attachment_content_mock.return_value = APIControllerResponse(result='csv content'.encode())
    build_external_url_for_attachment_mock.return_value = None
    async with app.run_test() as pilot:
        # GIVEN
        search_work_items_mock.return_value = WorkItemSearchResult(
            total=2,
            response=JiraIssueSearchResponse(
                issues=jira_issues, next_page_token=None, is_last=None
            ),
        )
        main_screen = cast('MainScreen', app.screen)  # type:ignore[name-defined] # noqa: F821
        # WHEN
        await pilot.press('ctrl+r')
        await pilot.press('down')
        await pilot.press('enter')
        await pilot.press('6')
        await pilot.press('tab')
        await pilot.press('down')
        await pilot.press('down')
        await pilot.press('down')
        await pilot.press('ctrl+o')
        # THEN
        get_issue_mock.assert_called_once_with(issue_id_or_key='key-2')
        assert main_screen.issue_attachments_widget.issue_key == 'key-2'
        attachment_dt = main_screen.issue_attachments_widget.query_one(AttachmentsDataTable)
        assert attachment_dt.has_focus
        open_url_mock.assert_not_called()


@patch.object(JiraApp, 'open_url')
@patch('jiratui.widgets.attachments.attachments.build_external_url_for_attachment')
@patch('jiratui.widgets.screen.APIController.get_attachment_content')
@patch('jiratui.widgets.screen.APIController.get_issue')
@patch('jiratui.widgets.screen.MainScreen._search_work_items')
@patch('jiratui.widgets.screen.MainScreen.fetch_statuses')
@patch('jiratui.widgets.screen.MainScreen.fetch_issue_types')
@patch('jiratui.widgets.screen.MainScreen.fetch_projects')
@pytest.mark.asyncio
async def test_open_attachment_in_browser(
    search_projects_mock: AsyncMock,
    fetch_issue_types_mock: AsyncMock,
    fetch_statuses_mock: AsyncMock,
    search_work_items_mock: AsyncMock,
    get_issue_mock: AsyncMock,
    get_attachment_content_mock: AsyncMock,
    build_external_url_for_attachment_mock: Mock,
    open_url_mock: Mock,
    jira_issues: list[JiraIssue],
    app,
):
    app.config.search_results_truncate_work_item_summary = 10
    app.config.search_results_style_work_item_status = False
    app.config.search_results_style_work_item_type = False
    app.config.search_results_per_page = 10
    app.config.show_issue_web_links = False
    app.config.search_on_startup = False
    get_issue_mock.return_value = APIControllerResponse(
        result=JiraIssueSearchResponse(issues=[jira_issues[1]])
    )
    get_attachment_content_mock.return_value = APIControllerResponse(result='csv content'.encode())
    build_external_url_for_attachment_mock.return_value = 'foo.bar'
    async with app.run_test() as pilot:
        # GIVEN
        search_work_items_mock.return_value = WorkItemSearchResult(
            total=2,
            response=JiraIssueSearchResponse(
                issues=jira_issues, next_page_token=None, is_last=None
            ),
        )
        main_screen = cast('MainScreen', app.screen)  # type:ignore[name-defined] # noqa: F821
        # WHEN
        await pilot.press('ctrl+r')
        await pilot.press('down')
        await pilot.press('enter')
        await pilot.press('6')
        await pilot.press('tab')
        await pilot.press('down')
        await pilot.press('ctrl+o')
        # THEN
        get_issue_mock.assert_called_once_with(issue_id_or_key='key-2')
        assert main_screen.issue_attachments_widget.issue_key == 'key-2'
        attachment_dt = main_screen.issue_attachments_widget.query_one(AttachmentsDataTable)
        assert attachment_dt.has_focus
        open_url_mock.assert_called_once_with('foo.bar')


@patch.object(JiraApp, 'open_url')
@patch('jiratui.widgets.screen.APIController.get_attachment_content')
@patch('jiratui.widgets.screen.APIController.get_issue')
@patch('jiratui.widgets.screen.MainScreen._search_work_items')
@patch('jiratui.widgets.screen.MainScreen.fetch_statuses')
@patch('jiratui.widgets.screen.MainScreen.fetch_issue_types')
@patch('jiratui.widgets.screen.MainScreen.fetch_projects')
@pytest.mark.asyncio
async def test_open_attachment_in_browser_with_reserved_filename_characters(
    search_projects_mock: AsyncMock,
    fetch_issue_types_mock: AsyncMock,
    fetch_statuses_mock: AsyncMock,
    search_work_items_mock: AsyncMock,
    get_issue_mock: AsyncMock,
    get_attachment_content_mock: AsyncMock,
    open_url_mock: Mock,
    jira_issues: list[JiraIssue],
    app,
):
    app.config.search_results_truncate_work_item_summary = 10
    app.config.search_results_style_work_item_status = False
    app.config.search_results_style_work_item_type = False
    app.config.search_results_per_page = 10
    app.config.show_issue_web_links = False
    app.config.search_on_startup = False
    app.config.jira_base_url = 'https://jira.example.com'
    jira_issues[1].attachments[1].filename = 'report #1 100%.txt'
    get_issue_mock.return_value = APIControllerResponse(
        result=JiraIssueSearchResponse(issues=[jira_issues[1]])
    )
    get_attachment_content_mock.return_value = APIControllerResponse(result='csv content'.encode())
    async with app.run_test() as pilot:
        # GIVEN
        search_work_items_mock.return_value = WorkItemSearchResult(
            total=2,
            response=JiraIssueSearchResponse(
                issues=jira_issues, next_page_token=None, is_last=None
            ),
        )
        main_screen = cast('MainScreen', app.screen)  # type:ignore[name-defined] # noqa: F821
        # WHEN
        await pilot.press('ctrl+r')
        await pilot.press('down')
        await pilot.press('enter')
        await pilot.press('6')
        await pilot.press('tab')
        await pilot.press('down')
        await pilot.press('ctrl+o')
        # THEN
        get_issue_mock.assert_called_once_with(issue_id_or_key='key-2')
        assert main_screen.issue_attachments_widget.issue_key == 'key-2'
        attachment_dt = main_screen.issue_attachments_widget.query_one(AttachmentsDataTable)
        assert attachment_dt.has_focus
        assert attachment_dt._selected_attachment_file_name == 'report #1 100%.txt'
        open_url_mock.assert_called_once_with(
            'https://jira.example.com/secure/attachment/2/report%20%231%20100%25.txt'
        )


@pytest.mark.parametrize(
    'file_type, content, expected_widget',
    [
        ('text/plain', b'hello world', TextArea),
        ('text/csv', b'hello world', TextArea),
        ('text/markdown', b'hello world', Markdown),
        ('application/json', b'{}', TextArea),
        ('application/xml', b'hello world', TextArea),
    ],
)
def test_build_file_attachment_widget(file_type: str, content: bytes, expected_widget: Type):
    widget = FileAttachmentWidget.build_widget(file_type, content)
    assert isinstance(widget, expected_widget)


def test_build_file_attachment_widget_for_unsupported_file_type():
    widget = FileAttachmentWidget.build_widget('image/svg', b'')
    assert widget is None


@patch('jiratui.widgets.attachments.attachments._image_support_is_enabled')
def test_build_file_attachment_widget_for_supported_image_file_type(
    image_support_is_enabled_mock: Mock,
):
    from textual_image.widget import Image

    image_support_is_enabled_mock.return_value = True
    widget = FileAttachmentWidget.build_widget(
        'image/gif',
        b'\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR\x00\x00\x00\x01\x00\x00\x00\x01\x01\x03\x00\x00\x00%\xdbV\xca\x00\x00\x00\x03PLTE\x00\x00\x00\xa7z=\xda\x00\x00\x00\x01tRNS\x00@\xe6\xd8f\x00\x00\x00\nIDAT\x08\xd7c`\x00\x00\x00\x02\x00\x01\xe2!\xbc3\x00\x00\x00\x00IEND\xaeB`\x82',
    )
    assert isinstance(widget, Image)

# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [unreleased]

### Bug Fixes

- Encode attachment filename when opening the URL in the browser. In https://github.com/whyisdifficult/jiratui/pull/418

### Minor Improvements

- Use SHA-1 references for GH actions in GH workflows. In https://github.com/whyisdifficult/jiratui/pull/417

## [1.21.1] 2026-12-31

### Bug Fixes

- Remove support for actionable tabbed content in the main screen's right-hand side panels. The actionable feature was
preventing the `right` and `left` key events from being handled properly. As a result it was not possible to move left
and right in text-based widgets when they were focused. In https://github.com/whyisdifficult/jiratui/pull/414

### Minor Improvements

- Bump `filelock` to `4.3.0`. https://github.com/whyisdifficult/jiratui/pull/411
- Bump `docutils`. https://github.com/whyisdifficult/jiratui/pull/415
- Bump `sphinx`. https://github.com/whyisdifficult/jiratui/pull/415
- Bump `myst-parser`. https://github.com/whyisdifficult/jiratui/pull/415
- Bump `sphinx-markdown-builder`. https://github.com/whyisdifficult/jiratui/pull/415
- Bump `sphinxcontrib-mermaid`. https://github.com/whyisdifficult/jiratui/pull/415
- Bump `sphinx-rtd-theme`. https://github.com/whyisdifficult/jiratui/pull/415

## [1.21.0] 2026-11-21

### Added

- Pressing `escape` in the main screen unfocus the widget currently focused. In https://github.com/whyisdifficult/jiratui/pull/406

### Minor Improvements

- Add `textual-speedups`. In https://github.com/whyisdifficult/jiratui/pull/406

## [1.20.0] 2026-11-14

### Added

- Add support for voting and watching issues. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/404

### Minor Improvements

- Bump `gitpython` to `3.2.1`. https://github.com/whyisdifficult/jiratui/pull/404
- Bump `python-dateutil` to `4.0.0`. https://github.com/whyisdifficult/jiratui/pull/404

## [1.19.0] 2026-11-08

### Added

- Add support for a context menu to execute commands on work items. By [@davidferlay](https://github.com/davidferlay) in https://github.com/whyisdifficult/jiratui/pull/401
- Add support for cloning work items in the UI. By [@davidferlay](https://github.com/davidferlay) in https://github.com/whyisdifficult/jiratui/pull/401
- Add support for archiving work items in the UI. This is only supported in Jira Cloud instances. By [@davidferlay](https://github.com/davidferlay) in https://github.com/whyisdifficult/jiratui/pull/401

### Minor Improvements

- Remove dependency `urllib3`. By [@booxter](https://github.com/booxter) in https://github.com/whyisdifficult/jiratui/pull/402

### Bug Fixes

- Jira DC: the assignee autocomplete ignored the search term because `user/assignable/search` was called with the
Cloud-only `query` parameter instead of `username`. Users returned by this endpoint are now also identified by their
username (`name`), as Jira DC users have no `accountId`.
Fixes https://github.com/whyisdifficult/jiratui/issues/397. By [@davidferlay](https://github.com/davidferlay) in https://github.com/whyisdifficult/jiratui/pull/398

## [1.18.0] 2026-10-15

### Added

- Use autocomplete to search for work items when creating a link between 2 items. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/383

### Bug Fixes

- When updating a work item, the `SelectWidget` instances created dynamically do not show the currently selected
option; when the option is not `NULL`. To solve the app will set the options and set the currently selected value AFTER
the widget is mounted. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/384

### Minor Improvements

- Refactor mounting of `SelectWidget` instances when editing a work item. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/385

## [1.17.0] 2026-10-10

### Added

- Add support for creating and updating the (Atlassian) Team custom field in Jira Cloud. By [@dvaske](https://github.com/dvaske) in https://github.com/whyisdifficult/jiratui/pull/376
- Add configuration option `search_results_columns` to allow users to define some of the columns to display in the
search results table. The default value is `None`. In this case the columns displayed are: `Key`, `Parent`, `Summary`,
`Type`, `Status` and `Summary`. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/374
- Add the setting `show_favourite_filters_in_jql_editor`. When enabled, the JQL Expression Editor lists the filters that
the user has favourite (starred) in Jira in its dropdown, next to the expressions in `pre_defined_jql_expressions`. By [@cullenstone1](https://github.com/cullenstone1) in https://github.com/whyisdifficult/jiratui/pull/375

### Minor Improvements

- Bump `gitpython` to `v3.1.62`. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/374
- Bump `virtualenv` to `v21.14.5`. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/374
- Bump `urllib3` to `v2.8.0`. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/374
- Bump `multidict` to `v6.9.1`. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/379
- Use `self.app.config.*` in `jiratui.widgets.screens.jql.py`. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/380
- Update in-app help with instructions for using `show_favourite_filters_in_jql_editor`. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/381

## [1.16.0] 2026-10-01

### Added

- Add support for mentioning users when editing text content. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/364
- Add support for updating comments. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/367
- Add support for new custom field type. By [@cullenstone1](https://github.com/cullenstone1) in https://github.com/whyisdifficult/jiratui/pull/366

### Minor Improvements

- Refactor UI of the screen that displays the application settings. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/365

### Bug Fixes

- Fix Jira Server sprint strings in work item details. By [@jesko2004](https://github.com/jesko2004) in https://github.com/whyisdifficult/jiratui/pull/361
- Do not display empty configuration settings in the config screen. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/369

## [1.15.0] 2026-09-21

### Added

- Add support for mentioning users in comments. Typing `@` (or pressing `ctrl+@`) while writing a comment on
Jira Cloud (API v3) opens a user search; selecting a user inserts an `@[Name](accountId)` token that is
submitted as an ADF `mention` node. Resolves [#125](https://github.com/whyisdifficult/jiratui/issues/125). By [@mrsnakeoil](https://github.com/mrsnakeoil)
- Add support for mentioning users when creating new work items. Typing `@` (or pressing `ctrl+@`) while writing text
in a textarea-based field on Jira Cloud (API v3) opens a user search; selecting a user inserts an `@[Name](accountId)`
token that is submitted as an ADF `mention` node. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/353
- Add a new keybind to focus the status dropdown when editing work item details. Using the legacy keybinding pressing
`z` will focus the status dropdown. Using the standard keybinding pressing `alt+z` will focus the status dropdown. By
[@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/353

### Minor Improvements

- Bump `anyio` to `v4.15.1`. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/353
- Bump `textual` to `v8.2.8`. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/353
- Bump `click` to `v8.5.0`. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/353
- Bump `python-json-logger` to `v4.2.0`. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/353
- Show/Hide details form and use a striped background. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/358
- Show/Hide info tab widgets and use a striped background. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/358
- Add tests for actions and bindings. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/359

### Bug Fixes

- Remove `Actionable` behaviour from `ADFMarkdownTextAreaWidget` and `PlainTextTextAreaWidget`. This was causing issues
with some key presses when writing text into the textarea. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/353

## [1.14.0] 2026-09-13

### Added

- Extract and display web links found in Markdown context. If links are found in the content then a collapsible section
will appear in the Info tab's text panes (description, environment, etc.) so the use can open the desired
links. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/347

### Minor Improvements

- Add tests for extracting urls from Markdown content and make sure to extract unique URLs only. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/351
- Bump `gitpython` to version `3.1.59`; in https://github.com/whyisdifficult/jiratui/pull/348

## [1.13.1] 2026-08-28

### Added

- Add support for new keybindings to focus the next and the previous tab. Using the standard style users can press
`h, left` to focus the previous tab and `l, right` to focus the next. Using the legacy style users can press
`left` to focus the previous tab and `right` to focus the next. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/341

### Bug Fixes

- Fix bug that prevent users from creating new work items. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/341

## [1.13.0] 2026-08-24

### Added

- Support for keybindings styles. The app now supports a `legacy` style (default) or a `standard` style. This can be
configured in the config file via the variable `key_bindings_style`. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/327
- Support autocomplete for selecting parent key in the details tab. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/329
- Add a new CLI command `configure create` to generate a configuration file with the minimum required settings for a first launch. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/331
- Fix parent-key autocomplete to skip child work item when updating work item details. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/330
- Add ability to delete subtasks. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/335
- Add ability view details using the quick-view screen for items in the search results table. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/336
- Add a new CLI command `jiratui issues new` to create work items. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/337

### Bug Fixes

- `APIController.search_projects()` and `APIController.list_all_active_users_in_group()` returned `success=True` when
a request raised an exception, so callers could not tell a failure apart from an empty result. The main screen relies
on `success` to notify the user, which meant that a failure to fetch the projects, e.g. a TLS error, left the projects
dropdown silently empty. By [@devHaitham481](https://github.com/devHaitham481) in https://github.com/whyisdifficult/jiratui/pull/328
- Fix logic that updates a work item to allow updating the reporter. By [@DriesOlbrechts](https://github.com/DriesOlbrechts) in https://github.com/whyisdifficult/jiratui/pull/322
- Fix bug in pagination logic within the search results table. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/327

### Minor Improvements

- Bump `gitpython` to version `3.1.58`; in https://github.com/whyisdifficult/jiratui/pull/325
- Bump `aiohttp` to version `3.14.3`; in https://github.com/whyisdifficult/jiratui/pull/325
- Introduce and use a `SupportedActions` `Enum` class for all available actions. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/333
- Show keybindings in the main screen's widgets based on the selected keybinding style. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/334
- Use `^f` to select files in the configuration app. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/339
- Autocomplete the user's Jira account Id based on the test results. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/339

## [1.12.0] 2026-08-01

### Added

- Add a new CLI command `jiratui issues clone` to clone a work item. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/
- Add a new CLI command `jiratui issues delete` to delete a work item. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/
- Add new configuration option `use_cert_authentication`, to load client certs into SSLContext. By [wbh1](https://github.com/wbh1) in https://github.com/whyisdifficult/jiratui/pull/157

## [1.11.2] 2026-07-25

### Bug Fixes

- Update the logic that parses custom fields' `allowedValues` to accept new format. By [Sanjays2402](https://github.com/Sanjays2402) in https://github.com/whyisdifficult/jiratui/pull/312

### Minor Improvements

- Bump `gitpython` to version `3.1.54`; in https://github.com/whyisdifficult/jiratui/pull/309

## [1.11.1] 2026-07-24

### Bug Fixes

- Fixes bug in the logic that fetches the sprints of a project. When one of the project's boards does nto support
sprints the API fails to retrieve the sprints of the board and this brakes the entire logic. The solution is to let
`asyncio.gather()` to return the exceptions. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/308

## [1.11.0] 2026-07-24

### Added

- Add a new widget `SprintSelectionWidget` that will allow users to select a sprint when creating new work items.
This feature uses the Jira Software Cloud REST API. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/293
- Implement a client for the Jira Software Cloud REST API. The application can use this API to retrieve the sprints of a
project. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/293
- Add config variable `enable_logging` to enable/disable logging. The default is `False`. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/294
- Add support for specifying the status of a work item being created. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/295
- Add support for updating the sprint of a work item. This is only supported when the JiraTUI connects to the Jira Cloud
Platform. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/298
- Deprecate the config variable `custom_field_id_sprint` because the sprint field is now handled automatically as a
custom field. See https://github.com/whyisdifficult/jiratui/pull/298. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/300

### Bug Fixes

- Reset the form in the details tab every time the user performs a search. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/291
- Fix a bug that causes the application to fail when the user create a work item and provides the ID of a sprint. The
sprint ID must be passed to the API as `int` instead of `str`. The widget `SprintWidget` now returns its value as
an `int`. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/293
- Fixes the `ApplicationSession` class to work with async workers and contexts. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/293
- Make sure that if the current sprint of an item is "CLOSED" then it appears on the list of sprints available for
selection when editing the work item. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/300
- By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/300
- Use correct URL when viewing attachments using Jira Server. By [@samuelfirst](https://github.com/samuelfirst) in https://github.com/whyisdifficult/jiratui/pull/302

### Minor Improvements

- Bump `marklas` to version `0.8.6`. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/293
- Bump `pillow` to version `12.3.0`. https://github.com/whyisdifficult/jiratui/pull/301
- Bump `gitpython` to version `12.3.0`. https://github.com/whyisdifficult/jiratui/pull/301
- Bump `setuptools` to version `83.0.0`. https://github.com/whyisdifficult/jiratui/pull/305
- Unify the handling of `SprintSelectionWidget` and `IssueSprintField` as additional fields when viewing/editing the details of a work item. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/299
- Refactor `JiraIssue` and remove the `sprint` attribute to treat it as a custom field. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/299
- Improve the way we show the summary of work items in the CLI. By [@samuelfirst](https://github.com/samuelfirst) in https://github.com/whyisdifficult/jiratui/pull/297

### Documentation

- Add documentation related to required permissions. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/304

## [1.10.1] 2026-07-03

### Bug Fixes

- Fix bug that causes to show the flagged status of a work item even though the item is not flagged. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/289

## [1.10.0] 2026-07-03

### Added

- Add support for sessions using `ApplicationSession`. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/276
- Add support for remembering the last-used directory when uploading files. This uses `ApplicationSession`. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/276
- Add support for updating worklog entries. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/282
- **DEPRECATED**: pressing `^t` after selecting an item will no longer open the modal to log work for the item. Instead,
it will open the modal screen that displays the item's work log entries. The keybind `^t` will be removed in future
versions. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/282
- Adds a new widget called `EmptyTextAreaStaticWidget` to serve as a container to add the first content of an empty
textarea-based field in the Info tab. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/286

### Bug Fixes

- Fixes a bug when the user tries to add a new work log entry and the work item does not have time tracking data set. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/283
- Fix bugs in tests after fixing issues with the update of textarea-based fields in the Info tab. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/286
- Fix bug when editing textarea-based fields in the Info tab when the fields do not have content. By [@WangLaoShi](https://github.com/WangLaoShi) in https://github.com/whyisdifficult/jiratui/pull/281
- Fix bug that prevented flagging a work item. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/287

### Minor Improvements

- Move the checkbox for selecting the last use directory for uploading files to the top of the screen so it can
(un)checked first. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/277
- Set `config.enable_recent_history=True` as default. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/277
- Set `config.enable_goto=True` as default. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/277
- Bump `click`. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/282
- Bump `pydanticsettings`. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/282
- Bump `marklas`. By [@whyisdifficult](https://github.com/whyisdifficult) in
  - https://github.com/whyisdifficult/jiratui/pull/282
  - https://github.com/whyisdifficult/jiratui/pull/286
- Bump `pytest`. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/282
- Bump `ruff`. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/282
- Refactor worklog classes to make it possible to reuse some components. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/283
- Refactor screens and move them to jiratui.widgets.screens. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/

### Documentation

- Update developers documentation related to worklog management. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/283

## [1.9.1] 2026-06-18

### Minor Improvements

- Remove Unicode char for search action
- Update Github action to publish to PyPI

## [1.9.0] 2026-06-18

### Added

- Add config variable `show_keybinds_hints` to control whether to show keybinding hints in the tabs when the user
selects a work item. the default is `False`, i.e. no hints are shown; by [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/252
- Add a new autocomplete widget to search and set the key of a work item parent when creating new work items; by [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/265
- After creating a new work item the main screen will now open a modal screen to show a quick view of the item just created. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/266
- Add a new modal screen to view a recent history of work items viewed/updated/created. This can be controlled via the `config.enable_recent_history` variable. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/267
- Add a new modal screen to quickly Go-To related items. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/268

### Minor Improvements

- Update dev, docs and lint dependencies; by [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/253
- Update github actions; by [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/254
- Updated `click` to version `8.4.1`. By [@whyisdifficult](https://github.com/whyisdifficult)
- Updated `textual-image` to version `0.13.2`. By [@whyisdifficult](https://github.com/whyisdifficult)
- Updated `marklas` to version `0.8.0`. By [@whyisdifficult](https://github.com/whyisdifficult)
- Updated `pytest` to version `0.9.1`. By [@whyisdifficult](https://github.com/whyisdifficult)
- Updated `pytest-asyncio` to version `1.4.0`. By [@whyisdifficult](https://github.com/whyisdifficult)

### Documentation

- Update configuration reference documentation to rename outdated env variable format; by [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/255
- Documentation for developers and contributors; by [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/263

## [1.8.1] - 2026-05-21

### Added

- Add a config variable `fetch_single_project`. When `default_project_key_or_id` is set the application will fetch a
single project from the API, the one indicated by `default_project_key_or_id`. This may speed up the launch. If this
variable is false then the app will fetch all the available projects. When `default_project_key_or_id` is not set
then `fetch_single_project` is ignored and all available projects will be fetched; by [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/247

### Minor Improvements

- Add missing tests by [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/244
- Update `textual` by [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/249
- Update `click` by [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/249
- Update `pydantic-settings` by [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/249

### Bug Fixes

- Fix bug that causes pixelated images (https://github.com/whyisdifficult/jiratui/issues/224) by [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/245
- Fix bug when the user cancels editing a rich-text field; by [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/247

## [1.8.0] - 2026-05-16

### Added

- Use `textual-autocomplete` to define a widget for selecting Jira users as assignees in the filters.
- Use `textual-autocomplete` to define a widget for selecting Jira users as assignees in the work item details pane.
- Use `textual-autocomplete` to define a widget for selecting Jira users as assignees when creating work items.
- Use `textual-autocomplete` to define a widget for selecting Jira users as reporters when creating work items.
- Add support for updating the reporter of a work item.
- Add Support for fields with `type:number` when we create new work items. By @whyisdifficult in https://github.com/whyisdifficult/jiratui/pull/203
- Update the search results table after deleting a work item; by [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/205
- Generate a `LabelsWidget` dynamically rather than defining the widget statically at compose time when the user is updating/editing a work item. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/229
- Update the `required` state of the parent field's widget based. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/229
- Add a new key binding to attach a file to a work item. You can now press `n`. The old binding `^u` still works but, it will be removed in future versions. By [@whyisdifficult](https://github.com/whyisdifficult)  in https://github.com/whyisdifficult/jiratui/pull/233
- Add support for editing rich-text fields such as Description, Environment, etc.. This uses [Marklas](https://github.com/byExist/marklas). By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/235
- Add new config variable `enable_updating_rich_text` to enable/disable editing fields that use rich text. The default is `True`. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/235
- Add new config variable `text_editor` to define the preferred command for editing fields that use rich text. The default is to use the system's default editor. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/235
- Add support for copying the content of textarea-based fields to the clipboard. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/235
- Add support for editing rich-text based fields when creating new work items. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/242

### Changed

- [DEPRECATED] support for `config.jira_user_group_id` is deprecated and will be removed in future versions. This is
no longer applicable because users can now be filtered using name/email address. With the introduction of the
autocomplete feature there is no need to fetch all the users anymore.
- Refactor the definition of widgets to make it easier to share them across different widgets and use
cases; by [@vkhitrin](https://github.com/vkhitrin) in https://github.com/whyisdifficult/jiratui/pull/163. This work in this PR
has been applied in this [PR](https://github.com/whyisdifficult/jiratui/pull/163) to make resolving conflicts more
manageable. By [@whyisdifficult](https://github.com/whyisdifficult)  in https://github.com/whyisdifficult/jiratui/pull/199
- Display rich-text based fields in tabs within the Info tab. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/242
- Refactor the UI for adding ew work items. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/242

### Bug Fixes

- Use the `--assignee-account-id` cli argument, in addition to the `config.jira_account_id` value to pre-define the
default reporting user when creating work items.
- Use relative URLs to download attachments when the user uses Jra DC instance.
- Fix a bug that prevented updating the parent of a work item. By @whyisdifficult in https://github.com/whyisdifficult/jiratui/pull/210
- Fix bug that display incorrect message when the user opens the modal screen to log work but does not log any work. By @whyisdifficult in https://github.com/whyisdifficult/jiratui/pull/210
- Fix bug that causes to show the datetime in the work log details in the incorrect timezone. Dates are now displayed in
local TZ. By @whyisdifficult in https://github.com/whyisdifficult/jiratui/pull/210

### Minor Improvements

- Add/remove/update tests.
- Refactor the class `UsersAutoComplete` to support custom search functions.
- Update the documentation to reflect changes in the way we can create new work items.
- Refactor some CSS classes used by the widgets used when creating and updating work items. By [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/225
- Bump `gitpython` from `3.1.46` to `3.1.47`. by [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/228
- Bump `click` from `8.3.2` to `8.3.3`. by [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/228
- Improve the way we handle comments, attachments and links. By [@whyisdifficult](https://github.com/whyisdifficult)  in https://github.com/whyisdifficult/jiratui/pull/233

## [1.7.0] - 2026-03-28

### Added

- Add support for defining custom styles for work item status and type colors via the `styling` configuration key; by [@stianse](https://github.com/stianse) in https://github.com/whyisdifficult/jiratui/pull/169
- Implement `active_sprint_on_startup` config flag by @spomata in https://github.com/whyisdifficult/jiratui/pull/170
- Add styles configuration by @stianse in https://github.com/whyisdifficult/jiratui/pull/169
- Allow customization of some components styling: priority, status and type by @whyisdifficult in https://github.com/whyisdifficult/jiratui/pull/173
- Use canonical value for styling work item statuses and types by @whyisdifficult in https://github.com/whyisdifficult/jiratui/pull/172

### Bug Fixes

- `search_on_startup` config value was always overridden by CLI by @spomata in https://github.com/whyisdifficult/jiratui/pull/168

### Changed

- Drop support for Python 3.10 and 3.11 by @whyisdifficult in https://github.com/whyisdifficult/jiratui/pull/184

### Minor Improvements

- Upgrade `textual` to `v8.2.0`
- Upgrade `pydantic-settings[yaml]`
- Upgrade `gitpython`
- Upgrade `click`
- Upgrade `textual-image`
- Upgrade `pytest-cov`
- Upgrade `pytest`
- Upgrade `pytest-asyncio`
- Upgrade `mypy`
- Upgrade `pre-commit`
- Upgrade `ruff`
- Bump requests from 2.32.4 to 2.33.0 by @dependabot[bot] in https://github.com/whyisdifficult/jiratui/pull/182
- Bump urllib3 from 2.5.0 to 2.6.3 by @dependabot[bot] in https://github.com/whyisdifficult/jiratui/pull/183
- Bump aiohttp from 3.13.1 to 3.13.3 by @dependabot[bot] in https://github.com/whyisdifficult/jiratui/pull/185
- Upgrade Independence used for generating documentation
- Improve SEO for the official website by @whyisdifficult in https://github.com/whyisdifficult/jiratui/pull/171

## [1.6.2] - 2025-11-22

- Fix a bug when the app tries to generate the widgets for custom fields and the field doesn't have a key; by [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/149

## [1.6.1] - 2025-11-20

- Add a configuration variable `enable_images_support` to enable/disable image support. By default, this feature is
enabled; by [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/146

## [1.6.0] - 2025-11-19

### Added

- Support for Python 3.14; by [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/133
- Fix for flagging issues when the "flagged" field is not part of any edit screen; by [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/137
- Support for displaying and updating the system field `components`; by [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/142
- Support for displaying and updating some custom field types; by [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/142
  - `com.atlassian.jira.plugin.system.customfieldtypes:url`
  - `com.atlassian.jira.plugin.system.customfieldtypes:multicheckboxes`
  - `com.atlassian.jira.plugin.system.customfieldtypes:float`
  - `com.atlassian.jira.plugin.system.customfieldtypes:select`
  - `com.atlassian.jira.plugin.system.customfieldtypes:datetime`
  - `com.atlassian.jira.plugin.system.customfieldtypes:textfield`
  - `com.atlassian.jira.plugin.system.customfieldtypes:datepicker`
  - `com.atlassian.jira.plugin.system.customfieldtypes:labels`
- Support for displaying and updating some system field types; by [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/142
  - `date`
  - `number`
- New config variable `enable_updating_additional_fields` to enable/disable the feature that allows users to view/update
some custom fields and system fields types; by [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/142
- Show the parent key (if present) in the search results table; by [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/141

### Minor Improvements

- Upgrade `textual` and other packages (linting and tests); by [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/132

## [1.5.0] - 2025-11-01

### Added

- Add support for displaying external links in ADF-based issue description; by [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/119
- Add support for flagging work items; by [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/127
- Add support for searching work items on startup; by [@vkhitrin](https://github.com/vkhitrin) in https://github.com/whyisdifficult/jiratui/pull/121
- Add support for a custom title; by [@vkhitrin](https://github.com/vkhitrin) in https://github.com/whyisdifficult/jiratui/pull/129

### Minor Improvements

- Improve searching work items on startup by waiting for workers to finish; by [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/123

## [1.4.0] - 2025-10-25

### Added

- Add support for time tracking; by [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/111
- Show Jira's global settings in the server information; by [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/111

### Bug Fixes

- Fix a bug that prevents searching tasks using JQL when the name of a project is "CF"; by [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/115
- Fix flaky tests; by [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/113

### Minor Improvements

- Remove the constant `APPLICATION_HELP` and replace it with a Markdown file that contains the in-app help; by [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/116
- Upgrade packages; by [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/117
    - `click` to `v8.3.0`
    - `pydantic-settings[yaml]` to `v2.11.0`
    - `python-json-logger` to `v4.0.0`
    - `textual[syntax]` to `v6.4.0`
    - `textual-dev` to `v1.8.0`

### Documentation

- Updated the documentation related to work logs; by [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/111

## [1.3.0] - 2025-10-14

### Added

- Enable using `^k` to copy to the clipboard the key of the issue selected/highlighted in the search results; by [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/92
- Enable using `^j` to copy to the clipboard the URL of the issue selected/highlighted in the search results; by [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/92
- Support for viewing (some) files attached to work items directly in the terminal. When the user selects an attachment
by pressing `enter` on a row, a modal screen is opened to download and display the file's content; by [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/99
- Support for opening attachments in the browser when the users preses `^o` on a selected/highlighted attachment; by [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/101
- A feature to create Git branches directly from the application's UI using the key of a work item as an initial name
for the branch. Git repositories can be configured in the config file; by [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/99
- [Issue-95] add support for adding comments using Jira DC; by [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/96

### Minor Improvements

- Improve the way we handle API exceptions and how we log them; by [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/89
- Upgrade `uv_build` build backend to `>=0.9.2,<0.10.0`.
- Refactor HTTP and JSON clients.
- Add hotkey `2` to focus the Info tab; by [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/104
- Use `python-magic` library to detect mime type when uploading files as attachments; by [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/105
- Update the way we display related tasks and subtasks to use border title and subtitles; by [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/106

### Bug Fixes

- Fix bug when adding comments using Jira DC platform. [Bug report](https://github.com/whyisdifficult/jiratui/issues/95)
- Fix sorting for search when using JQL. [Bug report](https://github.com/whyisdifficult/jiratui/issues/97) by [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/100
- [Issue-93] fix bug when displaying server info for Jira DC; by [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/94

### Documentation

- Update the dependencies for sphinx docs; by [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/87

## [1.2.0] - 2025-10-04

### Added

- New feature to allow users to filter search results in the current page. The feature can be controlled via the
settings `search_results_page_filtering_enabled` and `search_results_page_filtering_minimum_term_length`.
- Use `flat` buttons for search and for confirming quitting the app.
- Refactor the logic to navigate search result pages to use dynamic actions.
- Add support for full-text search.
- Add support for client-side certificates and SSL configuration
- Add support for Bearer authentication
- Add support for configuring bearer authentication via config variable `use_bearer_authentication`.
- Add configuration variable `cloud` to distinguish between on-premises and cloud platform.
- Add an option to define the default value of the `order by` widget.

### Bug Fixes

- Fix handling of the argument `ui --jql-expression-id` because it was not picking up the given expression
id. [Bug report](https://github.com/whyisdifficult/jiratui/issues/69)

### Documentation

- Update docs to add details on how to enable/disable the search results filtering feature
- Update README and docs with instructions on how to install the tool via Homebrew.
- Update in-app documentation and official documentation with instructions on how to use the UI.

### Misc

- Upgrade `textual` to `v6.1.0`
- Add `sphinxcontrib-mermaid` to support [Mermaid](https://mermaid.js.org/) diagrams in the documentation.

## [1.1.0] - 2025-09-20

### Added

- Support for Jira API v2
- Fetch the details of an issue after updating its details; by [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/62
- Add support for setting the theme of the UI on start up; by [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/63
- Support theme configuration in the config file; by [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/68

### Documentation

- Update the documentation to reflect the support for Jira API v2

## [1.0.0] - 2025-09-16

### Breaking Changes

- Add support for the [XDG Base Directory Specification](https://specifications.freedesktop.org/basedir-spec/latest/) to
make it easier to configure the application. The application will no longer use the environment variable
`JIRA_TUI_ENV_FILE`. Instead, all the configuration variables *MUST* be defined in the config file; by [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/52

### Added

- Use python-dateutil to parse date/times from the Jira API; by [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/47
- Add hot key to open an item in the browser when the item is selected/highlighted in the search results; by [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/48
- Documentation for AUR package; by [@trojkat](https://github.com/trojkat) in https://github.com/whyisdifficult/jiratui/pull/49
- Add support for updating the parent of a work item; by [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/55
- Add configuration variable to make confirming quitting optional; by [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/56

### Bug Fixes

- Fix bug in users selection dropdown when editing a work item by [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/46


### Documentation

- Add tool logo and update installation instructions; by [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/51
- Update logos for the website and add logo for the read-the-docs website; by [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/57

## New Contributors

- [@trojkat](https://github.com/trojkat) made their first contribution in https://github.com/whyisdifficult/jiratui/pull/49

## [0.2.0] - 2025-09-13

### Added

- Display (optional) custom fields of type text/textarea in the Info tab pane of an issue. Only custom fields that can
be edited will be displayed.
- Rename `Description` tab to `Info`.
- Add support for additional [ADF](https://developer.atlassian.com/cloud/jira/platform/apis/document/structure/) node types
- Add more tests
- Show a warning in the comments of an issue when the content of the comment can not be displayed
- Add a SECURITY file with the security policy by [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/11

### Changes

#### Application

- Remove dependency on [tonalite](https://github.com/Tiqets/tonalite) because it is not needed.
- Move `pre-commit` dependency to the `dev` group
- Update tests to use a mock config file
- Update `rtd` dependencies to use [sphinx-design](https://sphinx-design.readthedocs.io/en/latest/) by [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/10
- Update installation command for jiratui by [@rtpg](https://github.com/rtpg) in https://github.com/whyisdifficult/jiratui/pull/25

#### Project

- Update issue templates by [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/12
- Add template for requesting new features by [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/13
- Update issue templates with a template for bug report by [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/14
- Separate lint and tests jobs by [@whyisdifficult](https://github.com/whyisdifficult) in https://github.com/whyisdifficult/jiratui/pull/16

### New Contributors
- [@rtpg](https://github.com/rtpg) made their first contribution in https://github.com/whyisdifficult/jiratui/pull/25

## [0.1.1] - 2025-09-06

### Added

- Github workflow for publishing package to Test PyPi

### Updates

- Github workflow definitions
- License name and date
- User documentation
- Simplify pages of the main website

## [0.1.0] - 2025-09-01

### Added

- v0.1.0 First production-ready version of the tool.

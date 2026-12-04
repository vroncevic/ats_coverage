# -*- coding: UTF-8 -*-

'''
Module
    markdown_structure_updater.py
Copyright
    Copyright (C) 2024 - 2027 Vladimir Roncevic <elektron.ronca@gmail.com>
    ats_coverage is free software: you can redistribute it and/or modify it
    under the terms of the GNU General Public License as published by the
    Free Software Foundation, either version 3 of the License, or
    (at your option) any later version.
    ats_coverage is distributed in the hope that it will be useful, but
    WITHOUT ANY WARRANTY; without even the implied warranty of
    MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.
    See the GNU General Public License for more details.
    You should have received a copy of the GNU General Public License along
    with this program. If not, see <http://www.gnu.org/licenses/>.
Info
    Defines MarkdownStructureUpdater implementing IStructureDocUpdater structurally.
'''

from __future__ import annotations

from sys import stderr
from typing import ClassVar

from ats_coverage.core.model.doc_markers import DocMarker
from ats_coverage.core.model.tree_snapshot import TreeSnapshot
from ats_coverage.core.service.ipath_validator import IPathValidator

__author__ = 'Vladimir Roncevic'
__copyright__ = 'Copyright (C) 2024 - 2027 Vladimir Roncevic <elektron.ronca@gmail.com>'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_coverage/blob/dev/LICENSE'
__version__ = '5.0.2'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Updated'


class MarkdownStructureUpdater:
    '''
        Defines class MarkdownStructureUpdater implementing IStructureDocUpdater structurally.
        Updates the collapsible Markdown tree structure block in README.md.

        It defines:

            :attributes:
                | ENCODING - File encoding for reading and writing Markdown files.
                | STRUCTURE_SECTIONS - Supported structure heading titles.
                | CODE_FENCE_OPEN - Opening fenced code block line.
                | CODE_FENCE_CLOSE - Closing fenced code block line.
                | _validator - Path validator port.
            :methods:
                | __init__ - Initializes MarkdownStructureUpdater with path validator.
                | format_block - Formats TreeSnapshot into Markdown fenced code lines.
                | update_structure - Replaces the structure block inside target_path.
    '''

    ENCODING: ClassVar[str] = 'utf-8'
    STRUCTURE_SECTIONS: ClassVar[tuple[str, ...]] = (
        DocMarker.TOOL_STRUCTURE,
        DocMarker.FRAMEWORK_STRUCTURE,
    )
    CODE_FENCE_OPEN: ClassVar[str] = '```bash\n'
    CODE_FENCE_CLOSE: ClassVar[str] = '```\n'

    def __init__(self, validator: IPathValidator) -> None:
        '''
            Initializes MarkdownStructureUpdater with path validator port.

            :param validator: Path validator port.
            :exceptions: None.
        '''
        self._validator: IPathValidator = validator

    def format_block(self, snapshot: TreeSnapshot) -> list[str]:
        '''
            Formats a TreeSnapshot as a Markdown fenced code block.

            :param snapshot: Immutable TreeSnapshot to render.
            :return: List of formatted Markdown lines.
            :exceptions: None.
        '''
        summary: str = f'     {snapshot.dir_count} directories, {snapshot.file_count} files\n'

        return ['\n', self.CODE_FENCE_OPEN, *snapshot.lines, '\n', summary, self.CODE_FENCE_CLOSE]

    def update_structure(self, snapshot: TreeSnapshot, target_path: str) -> None:
        '''
            Replaces the structure tree block inside a Markdown file.

            :param snapshot: Immutable TreeSnapshot to render.
            :param target_path: Path to the target Markdown file.
            :exceptions:
                | TypeError: If target_path is not a str.
                | ValueError: If target_path is empty or does not exist.
        '''
        self._validator.check_exists(target_path)

        try:
            with open(target_path, 'r', encoding=self.ENCODING) as target_file:
                lines: list[str] = target_file.readlines()

        except (OSError, UnicodeDecodeError) as exc:
            stderr.write(f'{exc}\n')
            return

        new_lines: list[str] = []
        inside_structure: bool = False
        replace_mode: bool = False

        for line in lines:
            if DocMarker.HEADING_PREFIX in line and any(
                sec in line for sec in self.STRUCTURE_SECTIONS
            ):
                inside_structure = True
                new_lines.append(line)
                continue

            if inside_structure and DocMarker.HEADING_PREFIX in line and (
                DocMarker.CODE_COVERAGE in line
            ):
                inside_structure = False
                replace_mode = False
                new_lines.append(line)
                continue

            if inside_structure and DocMarker.SUMMARY_CLOSE in line:
                new_lines.append(line)
                new_lines.extend(self.format_block(snapshot))
                replace_mode = True
                continue

            if inside_structure and DocMarker.DETAILS_CLOSE in line:
                replace_mode = False
                new_lines.append(line)
                continue

            if not replace_mode:
                new_lines.append(line)

        try:
            with open(target_path, 'w', encoding=self.ENCODING) as target_file:
                target_file.writelines(new_lines)

        except (OSError, UnicodeDecodeError) as exc:
            stderr.write(f'{exc}\n')

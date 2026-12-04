# -*- coding: UTF-8 -*-

'''
Module
    rst_structure_updater.py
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
    Defines RstStructureUpdater implementing IStructureDocUpdater structurally.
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


class RstStructureUpdater:
    '''
        Defines class RstStructureUpdater implementing IStructureDocUpdater structurally.
        Updates the reStructuredText code-block tree structure in docs/source/index.rst.

        It defines:

            :attributes:
                | ENCODING - File encoding for reading and writing RST files.
                | STRUCTURE_SECTIONS - Supported structure heading titles.
                | INDENT_PREFIXES - Leading whitespace characters for indented RST blocks.
                | _validator - Path validator port.
            :methods:
                | __init__ - Initializes RstStructureUpdater with path validator.
                | format_block - Formats TreeSnapshot into indented RST lines.
                | update_structure - Replaces the structure block inside target_path.
    '''

    ENCODING: ClassVar[str] = 'utf-8'
    STRUCTURE_SECTIONS: ClassVar[tuple[str, ...]] = (
        DocMarker.TOOL_STRUCTURE,
        DocMarker.FRAMEWORK_STRUCTURE,
    )
    INDENT_PREFIXES: ClassVar[tuple[str, str]] = (' ', '\t')

    def __init__(self, validator: IPathValidator) -> None:
        '''
            Initializes RstStructureUpdater with path validator port.

            :param validator: Path validator port.
            :exceptions: None.
        '''
        self._validator: IPathValidator = validator

    def format_block(self, snapshot: TreeSnapshot) -> list[str]:
        '''
            Formats a TreeSnapshot as an indented reStructuredText code block body.

            :param snapshot: Immutable TreeSnapshot to render.
            :return: List of formatted RST lines.
            :exceptions: None.
        '''
        summary: str = f'     {snapshot.dir_count} directories, {snapshot.file_count} files\n'

        return ['\n', *snapshot.lines, '\n', summary, '\n']

    def update_structure(self, snapshot: TreeSnapshot, target_path: str) -> None:
        '''
            Replaces the structure tree block inside a reStructuredText file.

            :param snapshot: Immutable TreeSnapshot to render.
            :param target_path: Path to the target RST file.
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
            if any(sec in line for sec in self.STRUCTURE_SECTIONS):
                inside_structure = True
                new_lines.append(line)
                continue

            if inside_structure and DocMarker.RST_DIRECTIVE in line and (
                DocMarker.RST_CODE_BLOCK in line
            ):
                new_lines.append(line)
                new_lines.extend(self.format_block(snapshot))
                replace_mode = True
                continue

            if replace_mode and line.strip() and not line.startswith(self.INDENT_PREFIXES):
                inside_structure = False
                replace_mode = False

            if not replace_mode:
                new_lines.append(line)

        try:
            with open(target_path, 'w', encoding=self.ENCODING) as target_file:
                target_file.writelines(new_lines)

        except (OSError, UnicodeDecodeError) as exc:
            stderr.write(f'{exc}\n')

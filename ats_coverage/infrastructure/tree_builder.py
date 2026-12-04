# -*- coding: UTF-8 -*-

'''
Module
    tree_builder.py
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
    Defines DirectoryTreeBuilder adapter implementing ITreeBuilder structurally.
'''

from __future__ import annotations

from pathlib import Path
from typing import ClassVar

from ats_coverage.core.model.tree_snapshot import TreeSnapshot
from ats_coverage.core.service.ipath_validator import IPathValidator

__author__ = 'Vladimir Roncevic'
__copyright__ = 'Copyright (C) 2024 - 2027 Vladimir Roncevic <elektron.ronca@gmail.com>'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_coverage/blob/dev/LICENSE'
__version__ = '5.0.1'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Updated'


class DirectoryTreeBuilder:
    '''
        Defines class DirectoryTreeBuilder implementing ITreeBuilder structurally.
        Builds formatted ASCII directory trees for packages and single-file modules.

        It defines:

            :attributes:
                | PYCACHE_DIR - Ignored bytecode cache directory name.
                | HIDDEN_PREFIX - Prefix for hidden dotfiles and directories.
                | ROOT_INDENT - Indentation for root tree entry.
                | CHILD_PREFIX - Initial indentation prefix for child entries.
                | BRANCH_CONNECTOR - Tree connector for non-final items.
                | LAST_CONNECTOR - Tree connector for the final item.
                | CONTINUATION_INDENT - Prefix extension for non-final branches.
                | EMPTY_INDENT - Prefix extension for final branches.
                | _validator - Path validator port.
            :methods:
                | __init__ - Initializes DirectoryTreeBuilder with path validator.
                | walk_directory - Recursively builds tree lines and entry counts.
                | generate_tree - Builds a TreeSnapshot for the target project.
    '''

    PYCACHE_DIR: ClassVar[str] = '__pycache__'
    HIDDEN_PREFIX: ClassVar[str] = '.'
    ROOT_INDENT: ClassVar[str] = '    '
    CHILD_PREFIX: ClassVar[str] = '         '
    BRANCH_CONNECTOR: ClassVar[str] = '├── '
    LAST_CONNECTOR: ClassVar[str] = '└── '
    CONTINUATION_INDENT: ClassVar[str] = '│\xa0\xa0 '
    EMPTY_INDENT: ClassVar[str] = '    '

    def __init__(self, validator: IPathValidator) -> None:
        '''
            Initializes DirectoryTreeBuilder with path validator port.

            :param validator: Path validator port.
            :exceptions: None.
        '''
        self._validator: IPathValidator = validator

    def walk_directory(
        self,
        dir_path: Path,
        prefix: str = '',
    ) -> tuple[list[str], int, int]:
        '''
            Recursively builds formatted tree lines and counts directories and files.

            :param dir_path: Directory Path to traverse.
            :param prefix: Current line indentation prefix.
            :return: Tuple of (lines, directory_count, file_count).
            :exceptions: None.
        '''
        entries: list[Path] = sorted(
            (
                entry for entry in dir_path.iterdir()
                if entry.name != self.PYCACHE_DIR
                and not entry.name.startswith(self.HIDDEN_PREFIX)
            ),
            key=lambda item: item.name.lstrip('_').lower(),
        )
        lines: list[str] = []
        num_dirs: int = 0
        num_files: int = 0

        for index, entry in enumerate(entries):
            is_last: bool = index == len(entries) - 1
            connector: str = self.LAST_CONNECTOR if is_last else self.BRANCH_CONNECTOR

            if entry.is_dir():
                num_dirs += 1
                lines.append(f'{prefix}{connector}{entry.name}/\n')
                sub_lines, sub_dirs, sub_files = self.walk_directory(
                    entry,
                    f'{prefix}{self.EMPTY_INDENT if is_last else self.CONTINUATION_INDENT}',
                )
                lines.extend(sub_lines)
                num_dirs += sub_dirs
                num_files += sub_files
            else:
                num_files += 1
                lines.append(f'{prefix}{connector}{entry.name}\n')

        return lines, num_dirs, num_files

    def generate_tree(self, project_name: str) -> TreeSnapshot:
        '''
            Generates an immutable TreeSnapshot for a package directory or .py module.

            :param project_name: Project directory or top-level module name.
            :return: Immutable TreeSnapshot instance.
            :exceptions:
                | TypeError: If project_name is not a str.
                | ValueError: If project_name is empty or does not exist.
        '''
        _, is_dir = self._validator.resolve_target(project_name)

        if not is_dir:
            return TreeSnapshot(
                lines=(f'{self.ROOT_INDENT}{project_name}.py\n',),
                dir_count=0,
                file_count=1,
            )

        sub_lines, num_dirs, num_files = self.walk_directory(
            Path(project_name),
            prefix=self.CHILD_PREFIX,
        )

        all_lines: list[str] = [f'{self.ROOT_INDENT}{project_name}/\n', *sub_lines]

        return TreeSnapshot(
            lines=tuple(all_lines),
            dir_count=num_dirs + 1,
            file_count=num_files,
        )

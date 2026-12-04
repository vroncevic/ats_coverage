# -*- coding: UTF-8 -*-

'''
Module
    path_validator.py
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
    Defines PathValidator adapter implementing IPathValidator structurally.
'''

from __future__ import annotations

from pathlib import Path
from typing import ClassVar

__author__ = 'Vladimir Roncevic'
__copyright__ = 'Copyright (C) 2024 - 2027 Vladimir Roncevic <elektron.ronca@gmail.com>'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_coverage/blob/dev/LICENSE'
__version__ = '5.0.1'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Updated'


class PathValidator:
    '''
        Defines class PathValidator implementing IPathValidator structurally.
        Validates file and directory existence and resolves project target paths.

        It defines:

            :attributes:
                | PY_EXTENSION - Python module file extension.
            :methods:
                | check_exists - Validates that a file or directory path exists.
                | resolve_target - Validates a project name and returns (target_path, is_dir).
    '''

    PY_EXTENSION: ClassVar[str] = '.py'

    def check_exists(self, item_path: str, is_dir: bool = False) -> None:
        '''
            Validates that item_path is a non-empty string pointing to an existing path.

            :param item_path: File or directory path string.
            :param is_dir: True if item_path must be a directory, False for a file.
            :exceptions:
                | TypeError: If item_path is not a str.
                | ValueError: If item_path is empty or does not exist.
        '''
        if not isinstance(item_path, str):
            raise TypeError(
                f'Parameter item_path must be of type str, not {type(item_path).__name__}'
            )

        if not item_path:
            raise ValueError('Parameter item_path cannot be empty')

        target: Path = Path(item_path)

        if is_dir:
            if not target.is_dir():
                raise ValueError(f'Directory with name {item_path} does not exist')
        elif not target.is_file():
            raise ValueError(f'File with name {item_path} does not exist')

    def resolve_target(self, project_name: str) -> tuple[str, bool]:
        '''
            Validates project_name and resolves whether it refers to a directory or .py file.

            :param project_name: Project directory or top-level module name.
            :return: Tuple of resolved path string and boolean directory flag.
            :exceptions:
                | TypeError: If project_name is not a str.
                | ValueError: If project_name is empty or target does not exist.
        '''
        if not isinstance(project_name, str):
            raise TypeError(
                f'Parameter item_path must be of type str, not {type(project_name).__name__}'
            )

        if not project_name:
            raise ValueError('Parameter item_path cannot be empty')

        is_dir: bool = Path(project_name).is_dir()
        target_path: str = project_name if is_dir else f'{project_name}{self.PY_EXTENSION}'
        self.check_exists(target_path, is_dir=is_dir)

        return target_path, is_dir

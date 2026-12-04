# -*- coding: UTF-8 -*-

'''
Module
    ipath_validator.py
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
    Defines structural protocol IPathValidator for filesystem path validation.
'''

from __future__ import annotations

from typing import Protocol, runtime_checkable

__author__ = 'Vladimir Roncevic'
__copyright__ = 'Copyright (C) 2024 - 2027 Vladimir Roncevic <elektron.ronca@gmail.com>'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_coverage/blob/dev/LICENSE'
__version__ = '5.0.2'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Updated'


@runtime_checkable
class IPathValidator(Protocol):
    '''
        Defines structural protocol IPathValidator for validating file and directory paths.

        It defines:

            :attributes: None.
            :methods:
                | check_exists - Validates that a file or directory path exists.
                | resolve_target - Validates a project name and returns (target_path, is_dir).
    '''

    def check_exists(self, item_path: str, is_dir: bool = False) -> None:
        '''
            Validates that a file or directory path exists.

            :param item_path: Path string to validate.
            :param is_dir: True if item_path must be a directory, False for a file.
        '''

    def resolve_target(self, project_name: str) -> tuple[str, bool]:
        '''
            Validates a project name and determines whether it is a directory or module file.

            :param project_name: Project directory or top-level module name.
            :return: Tuple of validated path string and directory flag.
        '''

# -*- coding: UTF-8 -*-

'''
Module
    itree_builder.py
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
    Defines structural protocol ITreeBuilder for building project directory trees.
'''

from __future__ import annotations

from pathlib import Path
from typing import Protocol, runtime_checkable

from ats_coverage.core.model.tree_snapshot import TreeSnapshot

__author__ = 'Vladimir Roncevic'
__copyright__ = 'Copyright (C) 2024 - 2027 Vladimir Roncevic <elektron.ronca@gmail.com>'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_coverage/blob/dev/LICENSE'
__version__ = '5.0.1'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Updated'


@runtime_checkable
class ITreeBuilder(Protocol):
    '''
        Defines structural protocol ITreeBuilder for generating project tree snapshots.

        It defines:

            :attributes: None.
            :methods:
                | walk_directory - Recursively builds tree lines and counts.
                | generate_tree - Builds a TreeSnapshot for the given project name.
    '''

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
        '''

    def generate_tree(self, project_name: str) -> TreeSnapshot:
        '''
            Builds a TreeSnapshot for the specified project directory or module.

            :param project_name: Project name.
            :return: Immutable TreeSnapshot instance.
        '''

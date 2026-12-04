# -*- coding: UTF-8 -*-

'''
Module
    istructure_doc_updater.py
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
    Defines structural protocol IStructureDocUpdater for structure documentation writers.
'''

from __future__ import annotations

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
class IStructureDocUpdater(Protocol):
    '''
        Defines structural protocol IStructureDocUpdater for updating structure blocks.

        It defines:

            :attributes: None.
            :methods:
                | format_block - Formats TreeSnapshot into target document block lines.
                | update_structure - Writes a TreeSnapshot into the target document.
    '''

    def format_block(self, snapshot: TreeSnapshot) -> list[str]:
        '''
            Formats a TreeSnapshot into target document block lines.

            :param snapshot: Immutable TreeSnapshot to render.
            :return: List of formatted lines.
        '''

    def update_structure(self, snapshot: TreeSnapshot, target_path: str) -> None:
        '''
            Updates the structure block inside the target documentation file.

            :param snapshot: Immutable TreeSnapshot to render.
            :param target_path: Path to the target documentation file.
        '''

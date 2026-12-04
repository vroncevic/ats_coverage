# -*- coding: UTF-8 -*-

'''
Module
    icoverage_runner.py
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
    Defines structural protocol ICoverageRunner for code coverage execution.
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
class ICoverageRunner(Protocol):
    '''
        Defines structural protocol ICoverageRunner for running coverage analysis.

        It defines:

            :attributes: None.
            :methods:
                | is_initialized - Checks whether the runner is initialized.
                | run_coverage - Runs coverage collection and generates report files.
    '''

    def is_initialized(self) -> bool:
        '''
            Checks whether the coverage runner is initialized.

            :return: True if initialized, False otherwise.
        '''

    def run_coverage(self, project_name: str) -> None:
        '''
            Runs coverage collection and emits JSON, XML, and HTML reports.

            :param project_name: Project name (package directory or module name).
        '''

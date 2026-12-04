# -*- coding: UTF-8 -*-

'''
Module
    ireport_loader.py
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
    Defines structural protocol IReportLoader for loading coverage reports.
'''

from __future__ import annotations

from collections.abc import Mapping
from typing import Protocol, runtime_checkable

from ats_coverage.core.model.coverage_entry import CoverageEntry
from ats_coverage.core.model.coverage_report import CoverageReport

__author__ = 'Vladimir Roncevic'
__copyright__ = 'Copyright (C) 2024 - 2027 Vladimir Roncevic <elektron.ronca@gmail.com>'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_coverage/blob/dev/LICENSE'
__version__ = '5.0.1'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Updated'


@runtime_checkable
class IReportLoader(Protocol):
    '''
        Defines structural protocol IReportLoader for loading parsed coverage reports.

        It defines:

            :attributes: None.
            :methods:
                | parse_summary - Converts a raw summary mapping into CoverageEntry.
                | load_report - Loads a coverage report from file into CoverageReport.
    '''

    def parse_summary(
        self,
        name: str,
        summary: Mapping[str, object],
    ) -> CoverageEntry | None:
        '''
            Converts a raw summary dictionary into an immutable CoverageEntry.

            :param name: Module relative path or label.
            :param summary: Raw JSON summary mapping.
            :return: CoverageEntry if valid, None otherwise.
        '''

    def load_report(self, file_path: str) -> CoverageReport | None:
        '''
            Loads and parses a coverage report from the specified file path.

            :param file_path: Path to the JSON coverage report file.
            :return: Parsed CoverageReport or None if loading failed.
        '''

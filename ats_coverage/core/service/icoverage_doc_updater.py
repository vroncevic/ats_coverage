# -*- coding: UTF-8 -*-

'''
Module
    icoverage_doc_updater.py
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
    Defines structural protocol ICoverageDocUpdater for coverage report writers.
'''

from __future__ import annotations

from typing import Protocol, runtime_checkable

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
class ICoverageDocUpdater(Protocol):
    '''
        Defines structural protocol ICoverageDocUpdater for updating coverage artifacts.

        It defines:

            :attributes: None.
            :methods:
                | format_lines - Formats CoverageReport into target lines.
                | update_coverage - Writes coverage metrics to the target file.
    '''

    def format_lines(self, report: CoverageReport) -> list[str]:
        '''
            Formats CoverageReport entries and totals into target document lines.

            :param report: Parsed CoverageReport instance.
            :return: List of formatted lines.
        '''

    def update_coverage(self, report: CoverageReport, target_path: str) -> None:
        '''
            Updates the target file with metrics from the given CoverageReport.

            :param report: Parsed CoverageReport instance.
            :param target_path: Path to the target documentation or CSV file.
        '''

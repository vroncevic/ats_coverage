# -*- coding: UTF-8 -*-

'''
Module
    csv_coverage_updater.py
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
    Defines CsvCoverageUpdater adapter implementing ICoverageDocUpdater structurally.
'''

from __future__ import annotations

from pathlib import Path
from sys import stderr
from typing import ClassVar

from ats_coverage.core.model.coverage_report import CoverageReport
from ats_coverage.core.service.ipath_validator import IPathValidator

__author__ = 'Vladimir Roncevic'
__copyright__ = 'Copyright (C) 2024 - 2027 Vladimir Roncevic <elektron.ronca@gmail.com>'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_coverage/blob/dev/LICENSE'
__version__ = '5.0.2'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Updated'


class CsvCoverageUpdater:
    '''
        Defines class CsvCoverageUpdater implementing ICoverageDocUpdater structurally.
        Writes code coverage metrics to Sphinx coverage_table.csv.

        It defines:

            :attributes:
                | ENCODING - File encoding for writing CSV output.
                | CSV_HEADER - CSV column header row.
                | _validator - Path validator port.
            :methods:
                | __init__ - Initializes CsvCoverageUpdater with path validator.
                | format_lines - Formats CoverageReport rows as CSV lines.
                | update_coverage - Writes coverage metrics into target_path CSV file.
    '''

    ENCODING: ClassVar[str] = 'utf-8'
    CSV_HEADER: ClassVar[str] = '"Name", "Stmts", "Miss", "Cover"'

    def __init__(self, validator: IPathValidator) -> None:
        '''
            Initializes CsvCoverageUpdater with path validator port.

            :param validator: Path validator port.
            :exceptions: None.
        '''
        self._validator: IPathValidator = validator

    def format_lines(self, report: CoverageReport) -> list[str]:
        '''
            Formats CoverageReport entries and totals into CSV lines.

            :param report: Parsed CoverageReport instance.
            :return: List of CSV rows without trailing newline characters.
            :exceptions: None.
        '''
        csv_lines: list[str] = [self.CSV_HEADER]

        for entry in report.entries:
            csv_lines.append(
                f'"{entry.name}", "{entry.statements}", "{entry.missing}", "{entry.covered}%"'
            )

        total = report.total
        csv_lines.append(
            f'"{total.name}", "{total.statements}", "{total.missing}", "{total.covered}%"'
        )

        return csv_lines

    def update_coverage(self, report: CoverageReport, target_path: str) -> None:
        '''
            Validates parent directory and writes coverage CSV to target_path.

            :param report: Parsed CoverageReport instance.
            :param target_path: Path to coverage_table.csv.
            :exceptions:
                | TypeError: If target_path is not a str.
                | ValueError: If parent directory does not exist.
        '''
        if not isinstance(target_path, str):
            raise TypeError(
                f'Parameter target_path must be of type str, not {type(target_path).__name__}'
            )

        dir_path: Path = Path(target_path).parent
        self._validator.check_exists(str(dir_path), is_dir=True)
        csv_lines: list[str] = self.format_lines(report)

        try:

            with open(target_path, 'w', encoding=self.ENCODING) as csv_file:
                csv_file.write('\n'.join(csv_lines) + '\n')

        except OSError as exc:
            stderr.write(f'{exc}\n')

# -*- coding: UTF-8 -*-

'''
Module
    readme_coverage_updater.py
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
    Defines ReadmeCoverageUpdater adapter implementing ICoverageDocUpdater structurally.
'''

from __future__ import annotations

from sys import stderr
from typing import ClassVar

from ats_coverage.core.model.coverage_report import CoverageReport
from ats_coverage.core.model.doc_markers import DocMarker
from ats_coverage.core.service.ipath_validator import IPathValidator

__author__ = 'Vladimir Roncevic'
__copyright__ = 'Copyright (C) 2024 - 2027 Vladimir Roncevic <elektron.ronca@gmail.com>'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_coverage/blob/dev/LICENSE'
__version__ = '5.0.1'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Updated'


class ReadmeCoverageUpdater:
    '''
        Defines class ReadmeCoverageUpdater implementing ICoverageDocUpdater structurally.
        Replaces the Markdown coverage table inside README.md.

        It defines:

            :attributes:
                | ENCODING - File encoding for reading and writing README.md.
                | TABLE_HEADER - Markdown table header line.
                | TABLE_SEPARATOR - Markdown table column separator line.
                | _validator - Path validator port.
            :methods:
                | __init__ - Initializes ReadmeCoverageUpdater with path validator.
                | format_lines - Formats CoverageReport rows as Markdown table lines.
                | update_coverage - Updates the coverage table section in target_path.
    '''

    ENCODING: ClassVar[str] = 'utf-8'
    TABLE_HEADER: ClassVar[str] = '| Name | Stmts | Miss | Cover |\n'
    TABLE_SEPARATOR: ClassVar[str] = '|------|-------|------|-------|\n'

    def __init__(self, validator: IPathValidator) -> None:
        '''
            Initializes ReadmeCoverageUpdater with path validator port.

            :param validator: Path validator port.
            :exceptions: None.
        '''
        self._validator: IPathValidator = validator

    def format_lines(self, report: CoverageReport) -> list[str]:
        '''
            Formats CoverageReport entries and totals into Markdown table lines.

            :param report: Parsed CoverageReport instance.
            :return: List of Markdown table lines.
            :exceptions: None.
        '''
        table_lines: list[str] = ['\n', self.TABLE_HEADER, self.TABLE_SEPARATOR]

        for entry in report.entries:
            table_lines.append(
                f'| `{entry.name}` | {entry.statements} | {entry.missing} | {entry.covered}%|\n'
            )

        total = report.total
        table_lines.append(
            f'| **Total** | {total.statements} | {total.missing} | {total.covered}% |\n'
        )

        return table_lines

    def update_coverage(self, report: CoverageReport, target_path: str) -> None:
        '''
            Updates the Markdown code coverage table inside target_path.

            :param report: Parsed CoverageReport instance.
            :param target_path: Path to README.md.
            :exceptions:
                | TypeError: If target_path is not a str.
                | ValueError: If target_path is empty or does not exist.
        '''
        self._validator.check_exists(target_path)

        try:
            with open(target_path, 'r', encoding=self.ENCODING) as readme_file:
                lines: list[str] = readme_file.readlines()

        except (OSError, UnicodeDecodeError) as exc:
            stderr.write(f'{exc}\n')
            return

        new_lines: list[str] = []
        inside_coverage: bool = False
        inside_table: bool = False

        for line in lines:
            if DocMarker.HEADING_PREFIX in line and DocMarker.CODE_COVERAGE in line:
                inside_coverage = True
                new_lines.append(line)
                continue

            if inside_coverage and DocMarker.HEADING_PREFIX in line and DocMarker.DOCS in line:
                inside_coverage = False
                inside_table = False
                new_lines.append(line)
                continue

            if inside_coverage and DocMarker.SUMMARY_CLOSE in line:
                inside_table = True
                new_lines.append(line)
                new_lines.extend(self.format_lines(report))
                continue

            if inside_coverage and DocMarker.DETAILS_CLOSE in line:
                inside_table = False
                new_lines.append('\n')
                new_lines.append(line)
                continue

            if not inside_table:
                new_lines.append(line)

        try:
            with open(target_path, 'w', encoding=self.ENCODING) as update_file:
                update_file.writelines(new_lines)

        except (OSError, UnicodeDecodeError) as exc:
            stderr.write(f'{exc}\n')

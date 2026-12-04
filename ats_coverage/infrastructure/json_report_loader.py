# -*- coding: UTF-8 -*-

'''
Module
    json_report_loader.py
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
    Defines JsonReportLoader adapter implementing IReportLoader structurally.
'''

from __future__ import annotations

from collections.abc import Mapping
from json import JSONDecodeError, load
from sys import stderr
from typing import ClassVar

from ats_coverage.core.model.coverage_entry import CoverageEntry
from ats_coverage.core.model.coverage_report import CoverageReport
from ats_coverage.core.model.report_keys import ReportKey
from ats_coverage.core.service.imodule_path_resolver import IModulePathResolver
from ats_coverage.core.service.ipath_validator import IPathValidator

__author__ = 'Vladimir Roncevic'
__copyright__ = 'Copyright (C) 2024 - 2027 Vladimir Roncevic <elektron.ronca@gmail.com>'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_coverage/blob/dev/LICENSE'
__version__ = '5.0.1'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Updated'


class JsonReportLoader:
    '''
        Defines class JsonReportLoader implementing IReportLoader structurally.
        Loads JSON coverage reports and maps them into immutable CoverageReport models.

        It defines:

            :attributes:
                | ENCODING - File encoding for reading JSON reports.
                | TOTAL_LABEL - Label used for aggregated totals entry.
                | _validator - Path validator port.
                | _path_resolver - Module path resolver port.
            :methods:
                | __init__ - Initializes JsonReportLoader with injected ports.
                | load_report - Loads and parses a coverage JSON file.
                | parse_summary - Converts a raw summary mapping into CoverageEntry.
    '''

    ENCODING: ClassVar[str] = 'utf-8'
    TOTAL_LABEL: ClassVar[str] = 'Total'

    def __init__(
        self,
        validator: IPathValidator,
        path_resolver: IModulePathResolver,
    ) -> None:
        '''
            Initializes JsonReportLoader with validator and path resolver ports.

            :param validator: Path validator port.
            :param path_resolver: Module path resolver port.
            :exceptions: None.
        '''
        self._validator: IPathValidator = validator
        self._path_resolver: IModulePathResolver = path_resolver

    def parse_summary(
        self,
        name: str,
        summary: Mapping[str, object],
    ) -> CoverageEntry | None:
        '''
            Converts a raw summary dictionary into an immutable CoverageEntry.

            :param name: Module relative path or label.
            :param summary: Raw JSON summary mapping.
            :return: CoverageEntry if required fields are valid, None otherwise.
            :exceptions: None.
        '''
        raw_stmts: object = summary.get(ReportKey.NUM_STATEMENTS)
        raw_miss: object = summary.get(ReportKey.MISSING_LINES)
        raw_cover: object = summary.get(ReportKey.PERCENT_COVERED)

        if not isinstance(raw_stmts, int) or not isinstance(raw_miss, int):
            return None

        if not isinstance(raw_cover, str):
            return None

        return CoverageEntry(
            name=name,
            statements=raw_stmts,
            missing=raw_miss,
            covered=raw_cover,
        )

    def load_report(self, file_path: str) -> CoverageReport | None:
        '''
            Loads and validates a JSON coverage report into a CoverageReport model.

            :param file_path: Path to the JSON coverage report file.
            :return: Parsed CoverageReport or None if loading or parsing failed.
            :exceptions:
                | TypeError: If file_path is not a str.
                | ValueError: If file_path is empty or does not exist.
        '''
        self._validator.check_exists(file_path)

        try:
            with open(file_path, 'r', encoding=self.ENCODING) as loaded_file:
                raw_data: object = load(loaded_file)

        except (OSError, UnicodeDecodeError, JSONDecodeError) as exc:
            stderr.write(f'{exc}\n')
            return None

        if not isinstance(raw_data, Mapping):
            return None

        raw_files: object = raw_data.get(ReportKey.FILES)
        raw_totals: object = raw_data.get(ReportKey.TOTALS)

        if not isinstance(raw_files, Mapping) or not isinstance(raw_totals, Mapping):
            return None

        total_entry: CoverageEntry | None = self.parse_summary(self.TOTAL_LABEL, raw_totals)

        if total_entry is None:
            return None

        entries: list[CoverageEntry] = []

        for file_name, file_payload in raw_files.items():
            if not isinstance(file_name, str) or not isinstance(file_payload, Mapping):
                continue
            summary: object = file_payload.get(ReportKey.SUMMARY)

            if not isinstance(summary, Mapping):
                continue

            module_name: str = self._path_resolver.resolve_module_name(file_name)
            entry: CoverageEntry | None = self.parse_summary(module_name, summary)

            if entry is not None:
                entries.append(entry)

        return CoverageReport(entries=tuple(entries), total=total_entry)

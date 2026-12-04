# -*- coding: UTF-8 -*-

'''
Module
    json_report_loader_test.py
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
    Defines unit tests for JsonReportLoader.
'''

from __future__ import annotations

from json import dumps
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase, main

from ats_coverage.core.model.coverage_report import CoverageReport
from ats_coverage.infrastructure.json_report_loader import JsonReportLoader
from ats_coverage.infrastructure.module_path_resolver import ModulePathResolver
from ats_coverage.infrastructure.path_validator import PathValidator

__author__ = 'Vladimir Roncevic'
__copyright__ = 'Copyright (C) 2024 - 2027 Vladimir Roncevic <elektron.ronca@gmail.com>'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_coverage/blob/dev/LICENSE'
__version__ = '5.0.2'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Updated'


class JsonReportLoaderTestCase(TestCase):
    '''
        Defines unit tests for JsonReportLoader.

        It defines:

            :attributes: None.
            :methods:
                | test_load_valid_report - Verifies valid JSON maps to CoverageReport.
                | test_load_invalid_json_returns_none - Verifies malformed JSON returns None.
                | test_load_missing_keys_returns_none - Verifies incomplete payload returns None.
                | test_load_malformed_structures - Verifies non-dict root, bad totals, bad entries.
    '''

    def test_load_valid_report(self) -> None:
        '''
            Verifies JsonReportLoader parses a valid coverage JSON file into CoverageReport.

            :exceptions: None.
        '''
        loader: JsonReportLoader = JsonReportLoader(PathValidator(), ModulePathResolver())
        with TemporaryDirectory() as tmp_name:
            pkg_dir: Path = Path(tmp_name) / 'pkg'
            pkg_dir.mkdir()
            init_py: Path = pkg_dir / '__init__.py'
            init_py.write_text('', encoding='utf-8')
            report_file: Path = Path(tmp_name) / 'pkg.json'
            payload: dict[str, object] = {
                'files': {
                    str(init_py): {
                        'summary': {
                            'num_statements': 10,
                            'missing_lines': 1,
                            'percent_covered_display': '90',
                        }
                    }
                },
                'totals': {
                    'num_statements': 10,
                    'missing_lines': 1,
                    'percent_covered_display': '90',
                },
            }
            report_file.write_text(dumps(payload), encoding='utf-8')
            report: CoverageReport | None = loader.load_report(str(report_file))
            self.assertIsNotNone(report)
            assert report is not None
            self.assertEqual(len(report.entries), 1)
            self.assertEqual(report.entries[0].name, 'pkg/__init__.py')
            self.assertEqual(report.total.covered, '90')

    def test_load_invalid_json_returns_none(self) -> None:
        '''
            Verifies JsonReportLoader catches JSONDecodeError and returns None.

            :exceptions: None.
        '''
        loader: JsonReportLoader = JsonReportLoader(PathValidator(), ModulePathResolver())
        with TemporaryDirectory() as tmp_name:
            bad_file: Path = Path(tmp_name) / 'bad.json'
            bad_file.write_text('{not-json', encoding='utf-8')
            self.assertIsNone(loader.load_report(str(bad_file)))

    def test_load_missing_keys_returns_none(self) -> None:
        '''
            Verifies JsonReportLoader returns None when required keys or types are missing.

            :exceptions: None.
        '''
        loader: JsonReportLoader = JsonReportLoader(PathValidator(), ModulePathResolver())
        self.assertIsNone(loader.parse_summary('a', {'num_statements': 'bad'}))
        self.assertIsNone(loader.parse_summary('a', {'num_statements': 1, 'missing_lines': 0}))
        with TemporaryDirectory() as tmp_name:
            empty_file: Path = Path(tmp_name) / 'empty.json'
            empty_file.write_text('{}', encoding='utf-8')
            self.assertIsNone(loader.load_report(str(empty_file)))

    def test_load_malformed_structures(self) -> None:
        '''
            Verifies JsonReportLoader handles non-mapping root, invalid totals, and bad entries.

            :exceptions: None.
        '''
        loader: JsonReportLoader = JsonReportLoader(PathValidator(), ModulePathResolver())
        with TemporaryDirectory() as tmp_name:
            list_file: Path = Path(tmp_name) / 'list.json'
            list_file.write_text('[]', encoding='utf-8')
            self.assertIsNone(loader.load_report(str(list_file)))

            bad_totals: Path = Path(tmp_name) / 'bad_totals.json'
            bad_totals.write_text(dumps({'files': {}, 'totals': {}}), encoding='utf-8')
            self.assertIsNone(loader.load_report(str(bad_totals)))

            bad_entries: Path = Path(tmp_name) / 'bad_entries.json'
            payload: dict[str, object] = {
                'files': {
                    'not_mapping.py': 'invalid',
                    'bad_summary.py': {'summary': 'invalid'},
                },
                'totals': {
                    'num_statements': 0,
                    'missing_lines': 0,
                    'percent_covered_display': '100',
                },
            }
            bad_entries.write_text(dumps(payload), encoding='utf-8')
            report: CoverageReport | None = loader.load_report(str(bad_entries))
            self.assertIsNotNone(report)
            assert report is not None
            self.assertEqual(report.entries, ())


if __name__ == '__main__':
    main()

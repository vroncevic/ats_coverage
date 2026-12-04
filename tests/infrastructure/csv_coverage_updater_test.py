# -*- coding: UTF-8 -*-

'''
Module
    csv_coverage_updater_test.py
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
    Defines unit tests for CsvCoverageUpdater.
'''

from __future__ import annotations

from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase, main
from unittest.mock import patch

from ats_coverage.core.model.coverage_entry import CoverageEntry
from ats_coverage.core.model.coverage_report import CoverageReport
from ats_coverage.infrastructure.csv_coverage_updater import CsvCoverageUpdater
from ats_coverage.infrastructure.path_validator import PathValidator

__author__ = 'Vladimir Roncevic'
__copyright__ = 'Copyright (C) 2024 - 2027 Vladimir Roncevic <elektron.ronca@gmail.com>'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_coverage/blob/dev/LICENSE'
__version__ = '5.0.1'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Updated'


class CsvCoverageUpdaterTestCase(TestCase):
    '''
        Defines unit tests for CsvCoverageUpdater.

        It defines:

            :attributes: None.
            :methods:
                | test_update_coverage_writes_csv - Verifies CSV output formatting.
                | test_update_coverage_invalid_type_and_oserror - Verifies TypeError and OSError.
    '''

    def test_update_coverage_writes_csv(self) -> None:
        '''
            Verifies update_coverage writes valid CSV rows to coverage_table.csv.

            :exceptions: None.
        '''
        updater: CsvCoverageUpdater = CsvCoverageUpdater(PathValidator())
        report: CoverageReport = CoverageReport(
            entries=(CoverageEntry('pkg/a.py', 4, 1, '75'),),
            total=CoverageEntry('Total', 4, 1, '75'),
        )
        with TemporaryDirectory() as tmp_name:
            csv_file: Path = Path(tmp_name) / 'coverage_table.csv'
            updater.update_coverage(report, str(csv_file))
            content: str = csv_file.read_text(encoding='utf-8')
            self.assertIn('"Name", "Stmts", "Miss", "Cover"', content)
            self.assertIn('"pkg/a.py", "4", "1", "75%"', content)
            self.assertIn('"Total", "4", "1", "75%"', content)

    def test_update_coverage_invalid_type_and_oserror(self) -> None:
        '''
            Verifies TypeError on non-string path and graceful handling of OSError on write.

            :exceptions: None.
        '''
        updater: CsvCoverageUpdater = CsvCoverageUpdater(PathValidator())
        report: CoverageReport = CoverageReport(
            entries=(),
            total=CoverageEntry('Total', 0, 0, '100'),
        )
        with self.assertRaises(TypeError):
            updater.update_coverage(report, 123)  # type: ignore[arg-type]
        with TemporaryDirectory() as tmp_name:
            csv_file: Path = Path(tmp_name) / 'coverage_table.csv'
            with patch('builtins.open', side_effect=OSError('write error')):
                updater.update_coverage(report, str(csv_file))


if __name__ == '__main__':
    main()

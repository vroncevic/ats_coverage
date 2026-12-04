# -*- coding: UTF-8 -*-

'''
Module
    readme_coverage_updater_test.py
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
    Defines unit tests for ReadmeCoverageUpdater.
'''

from __future__ import annotations

from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase, main
from unittest.mock import mock_open, patch

from ats_coverage.core.model.coverage_entry import CoverageEntry
from ats_coverage.core.model.coverage_report import CoverageReport
from ats_coverage.infrastructure.path_validator import PathValidator
from ats_coverage.infrastructure.readme_coverage_updater import ReadmeCoverageUpdater

__author__ = 'Vladimir Roncevic'
__copyright__ = 'Copyright (C) 2024 - 2027 Vladimir Roncevic <elektron.ronca@gmail.com>'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_coverage/blob/dev/LICENSE'
__version__ = '5.0.2'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Updated'


class ReadmeCoverageUpdaterTestCase(TestCase):
    '''
        Defines unit tests for ReadmeCoverageUpdater.

        It defines:

            :attributes: None.
            :methods:
                | test_update_coverage_writes_table - Verifies Markdown table replacement.
                | test_update_coverage_handles_read_error - Verifies OSError on read and write.
    '''

    def test_update_coverage_writes_table(self) -> None:
        '''
            Verifies update_coverage replaces the coverage table inside README.md.

            :exceptions: None.
        '''
        updater: ReadmeCoverageUpdater = ReadmeCoverageUpdater(PathValidator())
        report: CoverageReport = CoverageReport(
            entries=(CoverageEntry('pkg/a.py', 4, 0, '100'),),
            total=CoverageEntry('Total', 4, 0, '100'),
        )
        with TemporaryDirectory() as tmp_name:
            readme: Path = Path(tmp_name) / 'README.md'
            readme.write_text(
                '# Title\n\n### Code coverage\n<details>\n<summary>Coverage</summary>\n'
                'old row\n</details>\n\n### Docs\n',
                encoding='utf-8',
            )
            updater.update_coverage(report, str(readme))
            updated: str = readme.read_text(encoding='utf-8')
            self.assertIn('| `pkg/a.py` | 4 | 0 | 100%|', updated)
            self.assertIn('| **Total** | 4 | 0 | 100% |', updated)
            self.assertNotIn('old row', updated)

    def test_update_coverage_handles_read_error(self) -> None:
        '''
            Verifies update_coverage catches OSError on file read without crashing.

            :exceptions: None.
        '''
        updater: ReadmeCoverageUpdater = ReadmeCoverageUpdater(PathValidator())
        report: CoverageReport = CoverageReport(
            entries=(),
            total=CoverageEntry('Total', 0, 0, '100'),
        )
        with TemporaryDirectory() as tmp_name:
            readme: Path = Path(tmp_name) / 'README.md'
            readme.write_text('# Empty\n', encoding='utf-8')
            with patch('builtins.open', side_effect=OSError('read error')):
                updater.update_coverage(report, str(readme))
            read_mock = mock_open(read_data='# Empty\n')
            with patch('builtins.open', side_effect=[read_mock.return_value, OSError('write err')]):
                updater.update_coverage(report, str(readme))


if __name__ == '__main__':
    main()

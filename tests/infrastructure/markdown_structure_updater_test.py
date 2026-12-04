# -*- coding: UTF-8 -*-

'''
Module
    markdown_structure_updater_test.py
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
    Defines unit tests for MarkdownStructureUpdater.
'''

from __future__ import annotations

from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase, main
from unittest.mock import mock_open, patch

from ats_coverage.core.model.tree_snapshot import TreeSnapshot
from ats_coverage.infrastructure.markdown_structure_updater import MarkdownStructureUpdater
from ats_coverage.infrastructure.path_validator import PathValidator

__author__ = 'Vladimir Roncevic'
__copyright__ = 'Copyright (C) 2024 - 2027 Vladimir Roncevic <elektron.ronca@gmail.com>'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_coverage/blob/dev/LICENSE'
__version__ = '5.0.2'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Updated'


class MarkdownStructureUpdaterTestCase(TestCase):
    '''
        Defines unit tests for MarkdownStructureUpdater.

        It defines:

            :attributes: None.
            :methods:
                | test_update_structure_replaces_block - Verifies Markdown tree replacement.
                | test_update_structure_handles_oserror - Verifies OSError is caught on read/write.
    '''

    def test_update_structure_replaces_block(self) -> None:
        '''
            Verifies update_structure replaces the collapsible structure block in README.md.

            :exceptions: None.
        '''
        updater: MarkdownStructureUpdater = MarkdownStructureUpdater(PathValidator())
        snapshot: TreeSnapshot = TreeSnapshot(
            lines=('    pkg/\n', '         └── __init__.py\n'),
            dir_count=1,
            file_count=1,
        )
        with TemporaryDirectory() as tmp_name:
            readme: Path = Path(tmp_name) / 'README.md'
            readme.write_text(
                '### Tool structure\n<details>\n<summary>Structure</summary>\n'
                'old tree\n</details>\n\n### Code coverage\n',
                encoding='utf-8',
            )
            updater.update_structure(snapshot, str(readme))
            updated: str = readme.read_text(encoding='utf-8')
            self.assertIn('    pkg/\n', updated)
            self.assertIn('1 directories, 1 files', updated)
            self.assertNotIn('old tree', updated)

    def test_update_structure_handles_oserror(self) -> None:
        '''
            Verifies update_structure catches OSError on read without crashing.

            :exceptions: None.
        '''
        updater: MarkdownStructureUpdater = MarkdownStructureUpdater(PathValidator())
        snapshot: TreeSnapshot = TreeSnapshot(lines=('    pkg/\n',), dir_count=1, file_count=0)
        with TemporaryDirectory() as tmp_name:
            readme: Path = Path(tmp_name) / 'README.md'
            readme.write_text('# Empty\n', encoding='utf-8')
            with patch('builtins.open', side_effect=OSError('read error')):
                updater.update_structure(snapshot, str(readme))
            read_mock = mock_open(read_data='# Empty\n')
            with patch('builtins.open', side_effect=[read_mock.return_value, OSError('write err')]):
                updater.update_structure(snapshot, str(readme))


if __name__ == '__main__':
    main()

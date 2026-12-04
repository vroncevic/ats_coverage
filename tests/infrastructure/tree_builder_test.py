# -*- coding: UTF-8 -*-

'''
Module
    tree_builder_test.py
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
    Defines unit tests for DirectoryTreeBuilder.
'''

from __future__ import annotations

from os import chdir, getcwd
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase, main

from ats_coverage.core.model.tree_snapshot import TreeSnapshot
from ats_coverage.infrastructure.path_validator import PathValidator
from ats_coverage.infrastructure.tree_builder import DirectoryTreeBuilder

__author__ = 'Vladimir Roncevic'
__copyright__ = 'Copyright (C) 2024 - 2027 Vladimir Roncevic <elektron.ronca@gmail.com>'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_coverage/blob/dev/LICENSE'
__version__ = '5.0.2'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Updated'


class DirectoryTreeBuilderTestCase(TestCase):
    '''
        Defines unit tests for DirectoryTreeBuilder.

        It defines:

            :attributes: None.
            :methods:
                | test_generate_tree_package - Verifies package tree generation and filtering.
                | test_generate_tree_single_module - Verifies single-module tree generation.
    '''

    def test_generate_tree_package(self) -> None:
        '''
            Verifies generate_tree traverses nested dirs and ignores hidden and __pycache__.

            :exceptions: None.
        '''
        builder: DirectoryTreeBuilder = DirectoryTreeBuilder(PathValidator())
        old_cwd: str = getcwd()
        with TemporaryDirectory() as tmp_name:
            chdir(tmp_name)
            try:
                pkg: Path = Path('sample_pkg')
                (pkg / 'sub').mkdir(parents=True)
                (pkg / '__pycache__').mkdir()
                (pkg / '.hidden').write_text('', encoding='utf-8')
                (pkg / '__init__.py').write_text('', encoding='utf-8')
                (pkg / 'sub' / 'mod.py').write_text('', encoding='utf-8')
                snapshot: TreeSnapshot = builder.generate_tree('sample_pkg')
                self.assertEqual(snapshot.dir_count, 2)
                self.assertEqual(snapshot.file_count, 2)
                joined: str = ''.join(snapshot.lines)
                self.assertIn('sample_pkg/', joined)
                self.assertIn('sub/', joined)
                self.assertNotIn('__pycache__', joined)
                self.assertNotIn('.hidden', joined)
            finally:
                chdir(old_cwd)

    def test_generate_tree_single_module(self) -> None:
        '''
            Verifies generate_tree handles single top-level .py module files.

            :exceptions: None.
        '''
        builder: DirectoryTreeBuilder = DirectoryTreeBuilder(PathValidator())
        old_cwd: str = getcwd()
        with TemporaryDirectory() as tmp_name:
            chdir(tmp_name)
            try:
                Path('tool_mod.py').write_text('x = 1\n', encoding='utf-8')
                snapshot: TreeSnapshot = builder.generate_tree('tool_mod')
                self.assertEqual(snapshot.dir_count, 0)
                self.assertEqual(snapshot.file_count, 1)
                self.assertEqual(snapshot.lines, ('    tool_mod.py\n',))
            finally:
                chdir(old_cwd)


if __name__ == '__main__':
    main()

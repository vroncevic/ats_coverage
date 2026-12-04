# -*- coding: UTF-8 -*-

'''
Module
    path_validator_test.py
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
    Defines unit tests for PathValidator.
'''

from __future__ import annotations

from os import chdir, getcwd
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase, main

from ats_coverage.infrastructure.path_validator import PathValidator

__author__ = 'Vladimir Roncevic'
__copyright__ = 'Copyright (C) 2024 - 2027 Vladimir Roncevic <elektron.ronca@gmail.com>'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_coverage/blob/dev/LICENSE'
__version__ = '5.0.2'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Updated'


class PathValidatorTestCase(TestCase):
    '''
        Defines unit tests for PathValidator.

        It defines:

            :attributes: None.
            :methods:
                | test_check_exists_errors - Verifies invalid type, empty, and missing paths.
                | test_resolve_target_dir_and_module - Verifies dir and single-file resolution.
    '''

    def test_check_exists_errors(self) -> None:
        '''
            Verifies check_exists raises TypeError and ValueError on invalid inputs.

            :exceptions: None.
        '''
        validator: PathValidator = PathValidator()
        with self.assertRaises(TypeError):
            validator.check_exists(123)  # type: ignore[arg-type]
        with self.assertRaises(ValueError):
            validator.check_exists('')
        with self.assertRaises(ValueError):
            validator.check_exists('nonexistent_dir_xyz', is_dir=True)
        with self.assertRaises(ValueError):
            validator.check_exists('nonexistent_file_xyz.py', is_dir=False)

    def test_resolve_target_dir_and_module(self) -> None:
        '''
            Verifies resolve_target handles directories, single .py files, and errors.

            :exceptions: None.
        '''
        validator: PathValidator = PathValidator()
        with self.assertRaises(TypeError):
            validator.resolve_target(123)  # type: ignore[arg-type]
        with self.assertRaises(ValueError):
            validator.resolve_target('')

        old_cwd: str = getcwd()
        with TemporaryDirectory() as tmp_name:
            chdir(tmp_name)
            try:
                Path('pkg').mkdir()
                Path('mod.py').write_text('x = 1\n', encoding='utf-8')
                self.assertEqual(validator.resolve_target('pkg'), ('pkg', True))
                self.assertEqual(validator.resolve_target('mod'), ('mod.py', False))
            finally:
                chdir(old_cwd)


if __name__ == '__main__':
    main()

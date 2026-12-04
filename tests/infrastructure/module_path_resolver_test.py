# -*- coding: UTF-8 -*-

'''
Module
    module_path_resolver_test.py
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
    Defines unit tests for ModulePathResolver.
'''

from __future__ import annotations

from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase, main
from unittest.mock import patch

from ats_coverage.infrastructure.module_path_resolver import ModulePathResolver

__author__ = 'Vladimir Roncevic'
__copyright__ = 'Copyright (C) 2024 - 2027 Vladimir Roncevic <elektron.ronca@gmail.com>'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_coverage/blob/dev/LICENSE'
__version__ = '5.0.1'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Updated'


class ModulePathResolverTestCase(TestCase):
    '''
        Defines unit tests for ModulePathResolver.

        It defines:

            :attributes: None.
            :methods:
                | test_resolve_nested_package_module - Verifies nested package path resolution.
                | test_resolve_non_package_file - Verifies empty string when no __init__.py.
                | test_resolve_unrelated_root_returns_empty - Verifies prefix mismatch returns ''.
    '''

    def test_resolve_nested_package_module(self) -> None:
        '''
            Verifies find_root_package and resolve_module_name on nested packages.

            :exceptions: None.
        '''
        resolver: ModulePathResolver = ModulePathResolver()
        with TemporaryDirectory() as tmp_name:
            pkg: Path = Path(tmp_name) / 'my_pkg' / 'sub'
            pkg.mkdir(parents=True)
            (Path(tmp_name) / 'my_pkg' / '__init__.py').write_text('', encoding='utf-8')
            (pkg / '__init__.py').write_text('', encoding='utf-8')
            mod_file: Path = pkg / 'worker.py'
            mod_file.write_text('x = 1\n', encoding='utf-8')
            self.assertEqual(
                resolver.resolve_module_name(str(mod_file)),
                'my_pkg/sub/worker.py',
            )

    def test_resolve_non_package_file(self) -> None:
        '''
            Verifies resolve_module_name returns empty string outside a Python package.

            :exceptions: None.
        '''
        resolver: ModulePathResolver = ModulePathResolver()
        with TemporaryDirectory() as tmp_name:
            lone_file: Path = Path(tmp_name) / 'script.py'
            lone_file.write_text('x = 1\n', encoding='utf-8')
            self.assertIsNone(resolver.find_root_package(str(lone_file)))
            self.assertEqual(resolver.resolve_module_name(str(lone_file)), '')

    def test_resolve_unrelated_root_returns_empty(self) -> None:
        '''
            Verifies resolve_module_name returns empty string if root does not prefix module path.

            :exceptions: None.
        '''
        resolver: ModulePathResolver = ModulePathResolver()
        with patch.object(resolver, 'find_root_package', return_value=Path('/unrelated/root')):
            self.assertEqual(resolver.resolve_module_name('/other/path/mod.py'), '')


if __name__ == '__main__':
    main()

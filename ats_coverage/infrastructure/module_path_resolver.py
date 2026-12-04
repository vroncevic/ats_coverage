# -*- coding: UTF-8 -*-

'''
Module
    module_path_resolver.py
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
    Defines ModulePathResolver adapter implementing IModulePathResolver structurally.
'''

from __future__ import annotations

from os.path import basename
from pathlib import Path
from typing import ClassVar

__author__ = 'Vladimir Roncevic'
__copyright__ = 'Copyright (C) 2024 - 2027 Vladimir Roncevic <elektron.ronca@gmail.com>'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_coverage/blob/dev/LICENSE'
__version__ = '5.0.1'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Updated'


class ModulePathResolver:
    '''
        Defines class ModulePathResolver implementing IModulePathResolver structurally.
        Resolves outermost package root and package-relative module paths.

        It defines:

            :attributes:
                | INIT_FILE - Package marker filename.
            :methods:
                | find_root_package - Finds the outermost directory containing __init__.py.
                | resolve_module_name - Computes package-relative module path string.
    '''

    INIT_FILE: ClassVar[str] = '__init__.py'

    def find_root_package(self, module_path: str) -> Path | None:
        '''
            Finds the outermost package directory containing __init__.py.

            :param module_path: File or package path string.
            :return: Root package Path or None if outside a package.
            :exceptions: None.
        '''
        root: Path | None = None
        current: Path = Path(module_path).resolve()

        while current.parent != current:
            if (current / self.INIT_FILE).exists():
                root = current

            current = current.parent

        return root

    def resolve_module_name(self, module_path: str) -> str:
        '''
            Computes the package-relative module path string for coverage reports.

            :param module_path: File path from coverage report.
            :return: Relative module path string or empty string if outside a package.
            :exceptions: None.
        '''
        root_package: Path | None = self.find_root_package(module_path)

        if root_package is None:
            return ''

        abs_name: str = str(Path(module_path).resolve())
        abs_root: str = str(root_package.resolve())

        if not abs_name.startswith(abs_root):
            return ''

        relative: str = abs_name[len(abs_root):].lstrip('/')

        return f'{basename(abs_root)}/{relative}'

# -*- coding: UTF-8 -*-

'''
Module
    imodule_path_resolver.py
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
    Defines structural protocol IModulePathResolver for package path resolution.
'''

from __future__ import annotations

from pathlib import Path
from typing import Protocol, runtime_checkable

__author__ = 'Vladimir Roncevic'
__copyright__ = 'Copyright (C) 2024 - 2027 Vladimir Roncevic <elektron.ronca@gmail.com>'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_coverage/blob/dev/LICENSE'
__version__ = '5.0.2'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Updated'


@runtime_checkable
class IModulePathResolver(Protocol):
    '''
        Defines structural protocol IModulePathResolver for resolving module paths.

        It defines:

            :attributes: None.
            :methods:
                | find_root_package - Finds the outermost package directory containing __init__.py.
                | resolve_module_name - Computes package-relative module path for reports.
    '''

    def find_root_package(self, module_path: str) -> Path | None:
        '''
            Finds the outermost package directory containing __init__.py.

            :param module_path: File or package path.
            :return: Root package Path or None if not inside a package.
        '''

    def resolve_module_name(self, module_path: str) -> str:
        '''
            Computes the package-relative module path string for coverage reports.

            :param module_path: File path from coverage report.
            :return: Relative module path string or empty string if outside a package.
        '''

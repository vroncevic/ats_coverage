# -*- coding: UTF-8 -*-

'''
Module
    factory_test.py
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
    Defines unit tests for CoverageAppFactory.
'''

from __future__ import annotations

from unittest import TestCase, main

from ats_coverage.core.service.icoverage_orchestrator import ICoverageOrchestrator
from ats_coverage.factory import CoverageAppFactory
from ats_coverage.provides import CoverageAppProvides

__author__ = 'Vladimir Roncevic'
__copyright__ = 'Copyright (C) 2024 - 2027 Vladimir Roncevic <elektron.ronca@gmail.com>'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_coverage/blob/dev/LICENSE'
__version__ = '5.0.2'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Updated'


class CoverageAppFactoryTestCase(TestCase):
    '''
        Defines unit tests for CoverageAppFactory.

        It defines:

            :attributes: None.
            :methods:
                | test_create_returns_valid_provides - Verifies factory creates wired bundle.
                | test_get_version - Verifies factory returns semantic version string.
    '''

    def test_create_returns_valid_provides(self) -> None:
        '''
            Verifies CoverageAppFactory.create returns a valid CoverageAppProvides bundle.

            :exceptions: None.
        '''
        provides: CoverageAppProvides = CoverageAppFactory.create()
        self.assertIsInstance(provides, CoverageAppProvides)
        self.assertIsInstance(provides.orchestrator, ICoverageOrchestrator)
        self.assertTrue(provides.orchestrator.is_initialized())

    def test_get_version(self) -> None:
        '''
            Verifies CoverageAppFactory.get_version returns package version string.

            :exceptions: None.
        '''
        self.assertEqual(CoverageAppFactory.get_version(), '5.0.2')


if __name__ == '__main__':
    main()

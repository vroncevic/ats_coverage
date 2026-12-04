# -*- coding: UTF-8 -*-

'''
Module
    test_runner.py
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
    Defines UnittestRunner adapter implementing ITestRunner structurally.
'''

from __future__ import annotations

from sys import modules, stdout
from typing import ClassVar
from unittest import TestLoader, TestSuite, TextTestRunner

__author__ = 'Vladimir Roncevic'
__copyright__ = 'Copyright (C) 2024 - 2027 Vladimir Roncevic <elektron.ronca@gmail.com>'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_coverage/blob/dev/LICENSE'
__version__ = '5.0.1'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Updated'


class UnittestRunner:
    '''
        Defines class UnittestRunner implementing ITestRunner structurally.
        Discovers and executes unittest test suites under tests/.

        It defines:

            :attributes:
                | TESTS_DIR - Default tests directory name.
                | TEST_PATTERN - Filename glob pattern for unittest discovery.
                | TOP_LEVEL_DIR - Top-level project directory for discovery.
                | VERBOSITY - Test runner verbosity level.
            :methods:
                | discover_tests - Discovers unit test suite under tests/.
                | run_tests - Discovers and executes unit tests for a project.
    '''

    TESTS_DIR: ClassVar[str] = 'tests'
    TEST_PATTERN: ClassVar[str] = '*_test.py'
    TOP_LEVEL_DIR: ClassVar[str] = '.'
    VERBOSITY: ClassVar[int] = 2

    def discover_tests(self) -> TestSuite:
        '''
            Discovers unit tests under the configured tests directory.

            :return: Discovered TestSuite instance.
            :exceptions: None.
        '''
        return TestLoader().discover(
            self.TESTS_DIR,
            pattern=self.TEST_PATTERN,
            top_level_dir=self.TOP_LEVEL_DIR,
        )

    def run_tests(self, project_name: str) -> None:
        '''
            Discovers and executes unit tests for the specified project.

            :param project_name: Project name.
            :exceptions: None.
        '''
        prefix: str = f'{project_name}.'

        for mod_name in [
            name for name in modules
            if name == project_name or name.startswith(prefix)
        ]:
            modules.pop(mod_name, None)

        suite: TestSuite = self.discover_tests()
        runner: TextTestRunner = TextTestRunner(verbosity=self.VERBOSITY)
        stdout.write('\n--- Test Report ---\n')
        runner.run(suite)

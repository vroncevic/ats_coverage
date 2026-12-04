# -*- coding: UTF-8 -*-

'''
Module
    coverage_runner.py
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
    Defines CoverageRunner adapter implementing ICoverageRunner structurally.
'''

from __future__ import annotations

from sys import gettrace, settrace, stdout
from typing import ClassVar

from coverage import Coverage

from ats_coverage.core.service.ipath_validator import IPathValidator
from ats_coverage.core.service.itest_runner import ITestRunner

__author__ = 'Vladimir Roncevic'
__copyright__ = 'Copyright (C) 2024 - 2027 Vladimir Roncevic <elektron.ronca@gmail.com>'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_coverage/blob/dev/LICENSE'
__version__ = '5.0.2'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Updated'


class CoverageRunner:
    '''
        Defines class CoverageRunner implementing ICoverageRunner structurally.
        Executes coverage collection and generates JSON, XML, and HTML reports.

        It defines:

            :attributes:
                | CONFIG_FILE - Coverage configuration filename.
                | HTML_DIR - Output directory for HTML coverage report.
                | _validator - Path validator port.
                | _test_runner - Unit test runner port.
            :methods:
                | __init__ - Initializes CoverageRunner with injected ports.
                | is_initialized - Checks whether the runner is initialized.
                | run_coverage - Runs coverage collection and emits reports.
    '''

    CONFIG_FILE: ClassVar[str] = '.coveragerc'
    HTML_DIR: ClassVar[str] = 'htmlcov'

    def __init__(self, validator: IPathValidator, test_runner: ITestRunner) -> None:
        '''
            Initializes CoverageRunner with validator and test runner ports.

            :param validator: Path validator port.
            :param test_runner: Unit test runner port.
            :exceptions: None.
        '''
        self._validator: IPathValidator = validator
        self._test_runner: ITestRunner = test_runner

    def is_initialized(self) -> bool:
        '''
            Checks whether validator and test runner ports are configured.

            :return: True if both ports are set, False otherwise.
            :exceptions: None.
        '''
        return self._validator is not None and self._test_runner is not None

    def run_coverage(self, project_name: str) -> None:
        '''
            Runs coverage measurement and saves JSON, XML, and HTML reports.

            :param project_name: Target project directory or module name.
            :exceptions:
                | TypeError: If project_name is not a str.
                | ValueError: If project_name is empty or target does not exist.
        '''
        self._validator.resolve_target(project_name)
        cov: Coverage = Coverage(
            source=[project_name],
            config_file=self.CONFIG_FILE,
            data_file=f'.coverage.{project_name}',
        )
        old_trace = gettrace()
        stdout.write('\n--- Starting coverage ---\n')
        cov.start()
        self._test_runner.run_tests(project_name)
        cov.stop()
        cov.save()
        settrace(old_trace)
        stdout.write('\n--- Coverage Report ---\n')
        cov.report()
        stdout.write('\n--- JSON Report ---\n')
        cov.json_report(outfile=f'{project_name}.json')
        stdout.write(f'\n--- JSON Report saved to {project_name}.json ---\n')
        stdout.write('\n--- XML Report ---\n')
        cov.xml_report(outfile=f'{project_name}.xml')
        stdout.write(f'\n--- XML Report saved to {project_name}.xml ---\n')
        stdout.write('\n--- HTML Report ---\n')
        cov.html_report(directory=self.HTML_DIR)
        stdout.write(f'\n--- HTML Report saved to {self.HTML_DIR} ---\n')

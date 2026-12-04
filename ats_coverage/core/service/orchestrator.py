# -*- coding: UTF-8 -*-

'''
Module
    orchestrator.py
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
    Defines CoverageOrchestrator service coordinating coverage and doc updates.
'''

from __future__ import annotations

from sys import stderr
from typing import ClassVar

from ats_coverage.core.model.coverage_report import CoverageReport
from ats_coverage.core.model.exit_code import ExitCode
from ats_coverage.core.model.tree_snapshot import TreeSnapshot
from ats_coverage.core.service.orchestrator_dependencies import OrchestratorDependencies

__author__ = 'Vladimir Roncevic'
__copyright__ = 'Copyright (C) 2024 - 2027 Vladimir Roncevic <elektron.ronca@gmail.com>'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_coverage/blob/dev/LICENSE'
__version__ = '5.0.2'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Updated'


class CoverageOrchestrator:
    '''
        Defines class CoverageOrchestrator implementing ICoverageOrchestrator structurally.
        Coordinates coverage measurement, report loading, tree building, and doc updates.

        It defines:

            :attributes:
                | DEFAULT_README_PATH - Default path to README.md.
                | DEFAULT_RST_PATH - Default path to Sphinx index.rst.
                | DEFAULT_CSV_PATH - Default path to coverage_table.csv.
                | _deps - Immutable orchestrator dependencies bundle.
            :methods:
                | __init__ - Initializes CoverageOrchestrator with injected ports.
                | is_initialized - Checks whether orchestrator dependencies are configured.
                | execute - Executes the full coverage and documentation update workflow.
    '''

    DEFAULT_README_PATH: ClassVar[str] = 'README.md'
    DEFAULT_RST_PATH: ClassVar[str] = 'docs/source/index.rst'
    DEFAULT_CSV_PATH: ClassVar[str] = 'docs/source/coverage_table.csv'

    def __init__(self, dependencies: OrchestratorDependencies) -> None:
        '''
            Initializes CoverageOrchestrator with its required service ports.

            :param dependencies: Immutable OrchestratorDependencies bundle.
            :exceptions: None.
        '''
        self._deps: OrchestratorDependencies = dependencies

    def is_initialized(self) -> bool:
        '''
            Checks whether orchestrator dependencies bundle is set.

            :return: True if dependencies are present, False otherwise.
            :exceptions: None.
        '''
        return self._deps is not None

    def execute(self, project_name: str) -> ExitCode:
        '''
            Runs coverage for project_name and updates documentation artifacts.

            :param project_name: Target project directory or module name.
            :return: Process ExitCode representing execution outcome.
            :exceptions: None.
        '''
        try:
            self._deps.coverage_runner.run_coverage(project_name)
            report: CoverageReport | None = self._deps.report_loader.load_report(
                f'{project_name}.json'
            )

            if report is None:
                stderr.write('ats_coverage: failed to generate coverage report\n')
                return ExitCode.REPORT_FAILED

            snapshot: TreeSnapshot = self._deps.tree_builder.generate_tree(project_name)
            self._deps.readme_coverage_updater.update_coverage(
                report, self.DEFAULT_README_PATH
            )
            self._deps.readme_structure_updater.update_structure(
                snapshot, self.DEFAULT_README_PATH
            )
            self._deps.csv_coverage_updater.update_coverage(
                report, self.DEFAULT_CSV_PATH
            )
            self._deps.rst_structure_updater.update_structure(
                snapshot, self.DEFAULT_RST_PATH
            )

            return ExitCode.OK

        except (ValueError, TypeError) as err:
            stderr.write(f'ats_coverage: {err}\n')
            return ExitCode.USAGE_OR_VALIDATION_ERROR

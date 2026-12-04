# -*- coding: UTF-8 -*-

'''
Module
    orchestrator_test.py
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
    Defines unit tests for CoverageOrchestrator.
'''

from __future__ import annotations

from unittest import TestCase, main
from unittest.mock import MagicMock

from ats_coverage.core.model.coverage_entry import CoverageEntry
from ats_coverage.core.model.coverage_report import CoverageReport
from ats_coverage.core.model.exit_code import ExitCode
from ats_coverage.core.model.tree_snapshot import TreeSnapshot
from ats_coverage.core.service.orchestrator import CoverageOrchestrator
from ats_coverage.core.service.orchestrator_dependencies import OrchestratorDependencies

__author__ = 'Vladimir Roncevic'
__copyright__ = 'Copyright (C) 2024 - 2027 Vladimir Roncevic <elektron.ronca@gmail.com>'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_coverage/blob/dev/LICENSE'
__version__ = '5.0.1'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Updated'


class CoverageOrchestratorTestCase(TestCase):
    '''
        Defines unit tests for CoverageOrchestrator.

        It defines:

            :attributes: None.
            :methods:
                | test_execute_success - Verifies full happy path workflow.
                | test_execute_report_none_returns_129 - Verifies missing report returns 129.
                | test_execute_validation_error_returns_128 - Verifies ValueError returns 128.
    '''

    def test_execute_success(self) -> None:
        '''
            Verifies execute runs coverage, loads report, builds tree, and updates docs.

            :exceptions: None.
        '''
        report: CoverageReport = CoverageReport(
            entries=(CoverageEntry('pkg/a.py', 2, 0, '100'),),
            total=CoverageEntry('Total', 2, 0, '100'),
        )
        snapshot: TreeSnapshot = TreeSnapshot(lines=('    pkg/\n',), dir_count=1, file_count=1)
        deps: OrchestratorDependencies = OrchestratorDependencies(
            coverage_runner=MagicMock(),
            report_loader=MagicMock(load_report=MagicMock(return_value=report)),
            tree_builder=MagicMock(generate_tree=MagicMock(return_value=snapshot)),
            readme_coverage_updater=MagicMock(),
            csv_coverage_updater=MagicMock(),
            readme_structure_updater=MagicMock(),
            rst_structure_updater=MagicMock(),
        )
        orchestrator: CoverageOrchestrator = CoverageOrchestrator(deps)
        self.assertTrue(orchestrator.is_initialized())
        self.assertEqual(orchestrator.execute('pkg'), ExitCode.OK)
        deps.readme_coverage_updater.update_coverage.assert_called_once()
        deps.csv_coverage_updater.update_coverage.assert_called_once()
        deps.readme_structure_updater.update_structure.assert_called_once()
        deps.rst_structure_updater.update_structure.assert_called_once()

    def test_execute_report_none_returns_129(self) -> None:
        '''
            Verifies execute returns REPORT_FAILED when report loader returns None.

            :exceptions: None.
        '''
        deps: OrchestratorDependencies = OrchestratorDependencies(
            coverage_runner=MagicMock(),
            report_loader=MagicMock(load_report=MagicMock(return_value=None)),
            tree_builder=MagicMock(),
            readme_coverage_updater=MagicMock(),
            csv_coverage_updater=MagicMock(),
            readme_structure_updater=MagicMock(),
            rst_structure_updater=MagicMock(),
        )
        orchestrator: CoverageOrchestrator = CoverageOrchestrator(deps)
        self.assertEqual(orchestrator.execute('pkg'), ExitCode.REPORT_FAILED)

    def test_execute_validation_error_returns_128(self) -> None:
        '''
            Verifies execute catches ValueError and returns USAGE_OR_VALIDATION_ERROR.

            :exceptions: None.
        '''
        runner = MagicMock()
        runner.run_coverage.side_effect = ValueError('missing dir')
        deps: OrchestratorDependencies = OrchestratorDependencies(
            coverage_runner=runner,
            report_loader=MagicMock(),
            tree_builder=MagicMock(),
            readme_coverage_updater=MagicMock(),
            csv_coverage_updater=MagicMock(),
            readme_structure_updater=MagicMock(),
            rst_structure_updater=MagicMock(),
        )
        orchestrator: CoverageOrchestrator = CoverageOrchestrator(deps)
        self.assertEqual(orchestrator.execute('missing'), ExitCode.USAGE_OR_VALIDATION_ERROR)


if __name__ == '__main__':
    main()

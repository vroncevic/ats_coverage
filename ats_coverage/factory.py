# -*- coding: UTF-8 -*-

'''
Module
    factory.py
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
    Defines CoverageAppFactory wiring internal adapters and services.
'''

from __future__ import annotations

from ats_coverage.core.service.orchestrator import CoverageOrchestrator
from ats_coverage.core.service.orchestrator_dependencies import OrchestratorDependencies
from ats_coverage.infrastructure.coverage_runner import CoverageRunner
from ats_coverage.infrastructure.csv_coverage_updater import CsvCoverageUpdater
from ats_coverage.infrastructure.json_report_loader import JsonReportLoader
from ats_coverage.infrastructure.markdown_structure_updater import MarkdownStructureUpdater
from ats_coverage.infrastructure.module_path_resolver import ModulePathResolver
from ats_coverage.infrastructure.path_validator import PathValidator
from ats_coverage.infrastructure.readme_coverage_updater import ReadmeCoverageUpdater
from ats_coverage.infrastructure.rst_structure_updater import RstStructureUpdater
from ats_coverage.infrastructure.test_runner import UnittestRunner
from ats_coverage.infrastructure.tree_builder import DirectoryTreeBuilder
from ats_coverage.provides import CoverageAppProvides

__author__ = 'Vladimir Roncevic'
__copyright__ = 'Copyright (C) 2024 - 2027 Vladimir Roncevic <elektron.ronca@gmail.com>'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_coverage/blob/dev/LICENSE'
__version__ = '5.0.2'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Updated'


class CoverageAppFactory:
    '''
        Defines class CoverageAppFactory for assembling ats_coverage components.

        It defines:

            :attributes: None.
            :methods:
                | create - Builds and wires all adapters and returns CoverageAppProvides.
                | get_version - Returns package version string.
    '''

    @classmethod
    def create(cls) -> CoverageAppProvides:
        '''
            Assembles all internal adapters and services into CoverageAppProvides.

            :return: Immutable CoverageAppProvides bundle.
            :exceptions: None.
        '''
        validator: PathValidator = PathValidator()
        path_resolver: ModulePathResolver = ModulePathResolver()
        test_runner: UnittestRunner = UnittestRunner()
        deps: OrchestratorDependencies = OrchestratorDependencies(
            coverage_runner=CoverageRunner(validator, test_runner),
            report_loader=JsonReportLoader(validator, path_resolver),
            tree_builder=DirectoryTreeBuilder(validator),
            readme_coverage_updater=ReadmeCoverageUpdater(validator),
            csv_coverage_updater=CsvCoverageUpdater(validator),
            readme_structure_updater=MarkdownStructureUpdater(validator),
            rst_structure_updater=RstStructureUpdater(validator),
        )

        return CoverageAppProvides(orchestrator=CoverageOrchestrator(deps))

    @classmethod
    def get_version(cls) -> str:
        '''
            Returns package version string.

            :return: Semantic version string.
            :exceptions: None.
        '''
        return __version__

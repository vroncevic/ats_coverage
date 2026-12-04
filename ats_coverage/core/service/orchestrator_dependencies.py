# -*- coding: UTF-8 -*-

'''
Module
    orchestrator_dependencies.py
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
    Defines immutable OrchestratorDependencies bundle for CoverageOrchestrator.
'''

from __future__ import annotations

from dataclasses import dataclass

from ats_coverage.core.service.icoverage_doc_updater import ICoverageDocUpdater
from ats_coverage.core.service.icoverage_runner import ICoverageRunner
from ats_coverage.core.service.ireport_loader import IReportLoader
from ats_coverage.core.service.istructure_doc_updater import IStructureDocUpdater
from ats_coverage.core.service.itree_builder import ITreeBuilder

__author__ = 'Vladimir Roncevic'
__copyright__ = 'Copyright (C) 2024 - 2027 Vladimir Roncevic <elektron.ronca@gmail.com>'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_coverage/blob/dev/LICENSE'
__version__ = '5.0.1'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Updated'


@dataclass(frozen=True, slots=True)
class OrchestratorDependencies:
    '''
        Defines immutable bundle OrchestratorDependencies for CoverageOrchestrator.

        It defines:

            :attributes:
                | coverage_runner - Coverage runner port.
                | report_loader - Coverage report loader port.
                | tree_builder - Directory tree builder port.
                | readme_coverage_updater - Markdown coverage table updater port.
                | csv_coverage_updater - CSV coverage table updater port.
                | readme_structure_updater - Markdown structure block updater port.
                | rst_structure_updater - reStructuredText structure block updater port.
            :methods: None.
    '''

    coverage_runner: ICoverageRunner
    report_loader: IReportLoader
    tree_builder: ITreeBuilder
    readme_coverage_updater: ICoverageDocUpdater
    csv_coverage_updater: ICoverageDocUpdater
    readme_structure_updater: IStructureDocUpdater
    rst_structure_updater: IStructureDocUpdater

# -*- coding: UTF-8 -*-

'''
Module
    coverage_runner_test.py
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
    Defines unit tests for CoverageRunner and UnittestRunner.
'''

from __future__ import annotations

from os import chdir, getcwd
from pathlib import Path
from sys import modules, path as sys_path
from tempfile import TemporaryDirectory
from unittest import TestCase, main
from unittest.mock import MagicMock, patch

from ats_coverage.infrastructure.coverage_runner import CoverageRunner
from ats_coverage.infrastructure.path_validator import PathValidator
from ats_coverage.infrastructure.test_runner import UnittestRunner

__author__ = 'Vladimir Roncevic'
__copyright__ = 'Copyright (C) 2024 - 2027 Vladimir Roncevic <elektron.ronca@gmail.com>'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_coverage/blob/dev/LICENSE'
__version__ = '5.0.1'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Updated'


class CoverageRunnerTestCase(TestCase):
    '''
        Defines unit tests for CoverageRunner and UnittestRunner.

        It defines:

            :attributes: None.
            :methods:
                | test_is_initialized - Verifies CoverageRunner initialization status.
                | test_run_coverage_invokes_test_runner_and_stops - Verifies mocked coverage lifecycle.
                | test_run_coverage_generates_reports - Verifies JSON, XML, and HTML generation.
    '''

    def test_is_initialized(self) -> None:
        '''
            Verifies CoverageRunner reports initialized when ports are provided.

            :exceptions: None.
        '''
        runner: CoverageRunner = CoverageRunner(PathValidator(), UnittestRunner())
        self.assertTrue(runner.is_initialized())

    def test_run_coverage_invokes_test_runner_and_stops(self) -> None:
        '''
            Verifies CoverageRunner starts coverage, runs tests, stops, saves, and emits reports.

            :exceptions: None.
        '''
        mock_validator = MagicMock()
        mock_test_runner = MagicMock()
        mock_cov = MagicMock()
        runner: CoverageRunner = CoverageRunner(mock_validator, mock_test_runner)
        with patch('ats_coverage.infrastructure.coverage_runner.Coverage', return_value=mock_cov):
            runner.run_coverage('demo_pkg')
        mock_validator.resolve_target.assert_called_once_with('demo_pkg')
        mock_cov.start.assert_called_once()
        mock_test_runner.run_tests.assert_called_once_with('demo_pkg')
        mock_cov.stop.assert_called_once()
        mock_cov.save.assert_called_once()

    def test_run_coverage_generates_reports(self) -> None:
        '''
            Verifies CoverageRunner runs tests and emits JSON, XML, and HTML reports.

            :exceptions: None.
        '''
        runner: CoverageRunner = CoverageRunner(PathValidator(), UnittestRunner())
        old_cwd: str = getcwd()
        saved_tests: dict[str, object] = {
            name: modules.pop(name)
            for name in list(modules)
            if name == 'tests' or name.startswith('tests.')
        }
        with TemporaryDirectory() as tmp_name:
            chdir(tmp_name)
            sys_path.insert(0, tmp_name)
            try:
                pkg_dir: Path = Path('mini_pkg')
                pkg_dir.mkdir()
                (pkg_dir / '__init__.py').write_text(
                    'def add(left: int, right: int) -> int:\n    return left + right\n',
                    encoding='utf-8',
                )
                tests_dir: Path = Path('tests')
                tests_dir.mkdir()
                (tests_dir / '__init__.py').write_text('', encoding='utf-8')
                (tests_dir / 'mini_test.py').write_text(
                    'from unittest import TestCase\n'
                    'from mini_pkg import add\n'
                    'class MiniTest(TestCase):\n'
                    '    def test_add(self) -> None:\n'
                    '        self.assertEqual(add(1, 2), 3)\n',
                    encoding='utf-8',
                )
                runner.run_coverage('mini_pkg')
                self.assertTrue(Path('mini_pkg.json').is_file())
                self.assertTrue(Path('mini_pkg.xml').is_file())
                self.assertTrue(Path('htmlcov').is_dir())
            finally:
                chdir(old_cwd)
                if tmp_name in sys_path:
                    sys_path.remove(tmp_name)
                for name in list(modules):
                    if name == 'tests' or name.startswith('tests.'):
                        modules.pop(name, None)
                modules.update(saved_tests)  # type: ignore[arg-type]


if __name__ == '__main__':
    main()

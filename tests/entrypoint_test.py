# -*- coding: UTF-8 -*-

'''
Module
    entrypoint_test.py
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
    Defines unit and submodule integration tests for CLI entrypoint.
'''

from __future__ import annotations

from pathlib import Path
from runpy import run_path
from shutil import copy2, copytree
from subprocess import CompletedProcess, run
from tempfile import TemporaryDirectory
from unittest import TestCase, main
from unittest.mock import MagicMock, patch

from ats_coverage.core.model.exit_code import ExitCode
from ats_coverage.entrypoint import main as cli_main, run_cli

__author__ = 'Vladimir Roncevic'
__copyright__ = 'Copyright (C) 2024 - 2027 Vladimir Roncevic <elektron.ronca@gmail.com>'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_coverage/blob/dev/LICENSE'
__version__ = '5.0.2'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Updated'


class EntrypointTestCase(TestCase):
    '''
        Defines unit and integration tests for ats_coverage CLI entrypoint.

        It defines:

            :attributes: None.
            :methods:
                | test_run_cli_missing_args - Verifies missing args returns 128.
                | test_run_cli_executes_orchestrator - Verifies valid args invoke orchestrator.
                | test_main_delegates_to_run_cli - Verifies main uses sys.argv.
                | test_entrypoint_as_main_exits - Verifies __main__ guard exits cleanly.
                | test_submodule_invocation_end_to_end - Verifies coverage/ats_coverage.py flow.
    '''

    def test_run_cli_missing_args(self) -> None:
        '''
            Verifies run_cli returns USAGE_OR_VALIDATION_ERROR when project arg is missing.

            :exceptions: None.
        '''
        self.assertEqual(run_cli(['ats_coverage']), ExitCode.USAGE_OR_VALIDATION_ERROR)

    def test_run_cli_executes_orchestrator(self) -> None:
        '''
            Verifies run_cli creates provides bundle and executes orchestrator with project arg.

            :exceptions: None.
        '''
        mock_provides = MagicMock()
        mock_provides.orchestrator.execute.return_value = ExitCode.OK
        with patch('ats_coverage.entrypoint.CoverageAppFactory.create', return_value=mock_provides):
            self.assertEqual(run_cli(['ats_coverage', 'demo']), ExitCode.OK)
        mock_provides.orchestrator.execute.assert_called_once_with('demo')

    def test_main_delegates_to_run_cli(self) -> None:
        '''
            Verifies main() returns integer exit code from run_cli(sys.argv).

            :exceptions: None.
        '''
        with patch('ats_coverage.entrypoint.argv', ['ats_coverage']):
            self.assertEqual(cli_main(), int(ExitCode.USAGE_OR_VALIDATION_ERROR))

    def test_entrypoint_as_main_exits(self) -> None:
        '''
            Verifies executing entrypoint.py as __main__ exits with ExitCode.

            :exceptions: None.
        '''
        entry_file: str = str(
            Path(__file__).resolve().parent.parent / 'ats_coverage' / 'entrypoint.py'
        )
        with patch('sys.argv', ['ats_coverage']):
            with self.assertRaises(SystemExit) as ctx:
                run_path(entry_file, run_name='__main__')
        self.assertEqual(ctx.exception.code, int(ExitCode.USAGE_OR_VALIDATION_ERROR))

    def test_submodule_invocation_end_to_end(self) -> None:
        '''
            Simulates consumer repo running python3 coverage/ats_coverage.py dummy_pkg.

            :exceptions: None.
        '''
        repo_root: Path = Path(__file__).resolve().parent.parent
        with TemporaryDirectory() as tmp_name:
            workspace: Path = Path(tmp_name)
            sub_dir: Path = workspace / 'coverage'
            sub_dir.mkdir()
            copy2(repo_root / 'ats_coverage.py', sub_dir / 'ats_coverage.py')
            copytree(repo_root / 'ats_coverage', sub_dir / 'ats_coverage')

            pkg_dir: Path = workspace / 'dummy_pkg'
            pkg_dir.mkdir()
            (pkg_dir / '__init__.py').write_text(
                'def greet() -> str:\n    return "hi"\n',
                encoding='utf-8',
            )
            tests_dir: Path = workspace / 'tests'
            tests_dir.mkdir()
            (tests_dir / '__init__.py').write_text('', encoding='utf-8')
            (tests_dir / 'dummy_test.py').write_text(
                'from unittest import TestCase\n'
                'from dummy_pkg import greet\n'
                'class DummyTest(TestCase):\n'
                '    def test_greet(self) -> None:\n'
                '        self.assertEqual(greet(), "hi")\n',
                encoding='utf-8',
            )
            (workspace / 'README.md').write_text(
                '# Dummy\n\n### Tool structure\n<details>\n<summary>Structure</summary>\n'
                '</details>\n\n### Code coverage\n<details>\n<summary>Coverage</summary>\n'
                '</details>\n\n### Docs\n',
                encoding='utf-8',
            )
            docs_dir: Path = workspace / 'docs' / 'source'
            docs_dir.mkdir(parents=True)
            (docs_dir / 'index.rst').write_text(
                'Tool structure\n--------------\n\n.. code-block:: bash\n\n    old\n\n'
                'Next\n----\n',
                encoding='utf-8',
            )

            result: CompletedProcess[str] = run(
                ['python3', 'coverage/ats_coverage.py', 'dummy_pkg'],
                cwd=str(workspace),
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(result.returncode, int(ExitCode.OK), result.stderr)
            readme_text: str = (workspace / 'README.md').read_text(encoding='utf-8')
            self.assertIn('dummy_pkg/__init__.py', readme_text)
            self.assertIn('1 directories, 1 files', readme_text)
            csv_text: str = (docs_dir / 'coverage_table.csv').read_text(encoding='utf-8')
            self.assertIn('"dummy_pkg/__init__.py"', csv_text)


if __name__ == '__main__':
    main()

# -*- coding: UTF-8 -*-

'''
Module
    entrypoint.py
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
    Defines CLI entrypoint functions for ats_coverage.
'''

from __future__ import annotations

from collections.abc import Sequence
from sys import argv, exit as sys_exit, stderr

from ats_coverage.core.model.exit_code import ExitCode
from ats_coverage.factory import CoverageAppFactory
from ats_coverage.provides import CoverageAppProvides

__author__ = 'Vladimir Roncevic'
__copyright__ = 'Copyright (C) 2024 - 2027 Vladimir Roncevic <elektron.ronca@gmail.com>'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_coverage/blob/dev/LICENSE'
__version__ = '5.0.1'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Updated'


def run_cli(args: Sequence[str]) -> ExitCode:
    '''
        Executes CLI workflow from command-line arguments.

        :param args: Argument vector including script name at index 0.
        :return: Process ExitCode value.
        :exceptions: None.
    '''
    if len(args) < 2:
        stderr.write('Usage: ats_coverage <project_name>\n')
        return ExitCode.USAGE_OR_VALIDATION_ERROR

    provides: CoverageAppProvides = CoverageAppFactory.create()

    return provides.orchestrator.execute(args[1])


def main() -> int:
    '''
        Bootstraps and runs ats_coverage CLI using sys.argv.

        :return: Integer process exit code.
        :exceptions: None.
    '''
    return int(run_cli(argv))


if __name__ == '__main__':
    sys_exit(main())

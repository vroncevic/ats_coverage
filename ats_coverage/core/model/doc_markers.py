# -*- coding: UTF-8 -*-

'''
Module
    doc_markers.py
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
    Defines DocMarker enumeration for documentation section markers.
'''

from __future__ import annotations

from enum import StrEnum

__author__ = 'Vladimir Roncevic'
__copyright__ = 'Copyright (C) 2024 - 2027 Vladimir Roncevic <elektron.ronca@gmail.com>'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_coverage/blob/dev/LICENSE'
__version__ = '5.0.1'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Updated'


class DocMarker(StrEnum):
    '''
        Defines enumeration DocMarker for Markdown and reStructuredText markers.

        It defines:

            :attributes:
                | HEADING_PREFIX - Markdown H3 heading prefix.
                | CODE_COVERAGE - Code coverage section title.
                | DOCS - Docs section title.
                | TOOL_STRUCTURE - Tool structure section title.
                | FRAMEWORK_STRUCTURE - Framework structure section title.
                | SUMMARY_CLOSE - HTML summary closing tag.
                | DETAILS_CLOSE - HTML details closing tag.
                | RST_DIRECTIVE - reStructuredText directive prefix.
                | RST_CODE_BLOCK - reStructuredText code-block directive keyword.
            :methods: None.
    '''

    HEADING_PREFIX = '###'
    CODE_COVERAGE = 'Code coverage'
    DOCS = 'Docs'
    TOOL_STRUCTURE = 'Tool structure'
    FRAMEWORK_STRUCTURE = 'Framework structure'
    SUMMARY_CLOSE = '</summary>'
    DETAILS_CLOSE = '</details>'
    RST_DIRECTIVE = '..'
    RST_CODE_BLOCK = 'code-block'

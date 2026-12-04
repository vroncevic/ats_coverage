#!/bin/bash
#
# @brief   ats_coverage
# @version 5.0.1
# @date    Fri Aug 14 18:07:30 2027
# @company None, free software to use 2027
# @author  Vladimir Roncevic <elektron.ronca@gmail.com>
#

python3 ats_coverage.py ats_coverage
pylint ats_coverage ats_coverage.py > ats_coverage.report
echo "Done"

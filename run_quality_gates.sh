#!/bin/bash
#
# @brief   ats_coverage
# @version 5.0.2
# @date    Sat Aug 07 07:35:10 2027
# @company None, free software to use 2027
# @author  Vladimir Roncevic <elektron.ronca@gmail.com>
#

python3 gates/gates/interfaces_checker.py ats_coverage
python3 gates/gates/isp_checker.py ats_coverage
python3 gates/gates/limits_checker.py ats_coverage
python3 gates/gates/srp_checker.py ats_coverage

echo "Done"

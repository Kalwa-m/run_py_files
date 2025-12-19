import os
import sys

sys.path.append("/home/ubuntu/RPAEBBillingApi")
import time

from rpaebbills.ebbillfiles.JbvnlPrepaidMonthly import JbvnlPrepaidMonthly

JbvnlPrepaidMonthly('all', '', '', 1, '', '')

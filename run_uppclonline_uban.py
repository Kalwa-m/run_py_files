import os
import sys

sys.path.append("/home/ubuntu/RPAEBBillingApi")
import time

from rpaebbills.ebbillfiles.uppclonline_uban import UppclonlineUrban

UppclonlineUrban('all', '', '', 1, '', '')

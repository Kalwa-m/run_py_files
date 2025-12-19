import os
import sys

sys.path.append("/home/ubuntu/RPAEBBillingApi")
import time

from rpaebbills.ebbillfiles.BSES_RAJDHANI import BSES_RAJDHANI

BSES_RAJDHANI('all', '', '', 1, '', '')

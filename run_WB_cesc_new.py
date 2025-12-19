import os
import sys

sys.path.append("/home/ubuntu/RPAEBBillingApi")
import time

from rpaebbills.ebbillfiles.WB_cesc_new import WBCESC_New

WBCESC_New('all', '', '', 1, '', '')

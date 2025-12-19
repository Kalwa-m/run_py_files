import os
import sys

sys.path.append("/home/ubuntu/RPAEBBillingApi")
import time

from rpaebbills.ebbillfiles.odisha_TPNODL_new import Odisha_TPNODL_New

Odisha_TPNODL_New('all', '', '', 1, '', '')

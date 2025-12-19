import os
import sys

sys.path.append("/home/ubuntu/RPAEBBillingApi")
import time

from rpaebbills.ebbillfiles.odisha_TPWODL_new import Odisha_TPWODL_New

Odisha_TPWODL_New('all', '', '', 1, '', '')

import os
import sys

sys.path.append("/home/ubuntu/RPAEBBillingApi")
import time

from rpaebbills.ebbillfiles.odisha_TPSODL_new import Odisha_TPSODL_New

Odisha_TPSODL_New('all', '', '', 1, '', '')

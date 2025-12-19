import os
import sys

sys.path.append("/home/ubuntu/RPAEBBillingApi")
import time

from rpaebbills.ebbillfiles.ap_dp import ApdpNew

ApdpNew('all', '', '', 1, '', '')

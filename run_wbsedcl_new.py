import os
import sys

sys.path.append("/home/ubuntu/RPAEBBillingApi")
import time

from rpaebbills.ebbillfiles.wbsedcl_new import WbsedclNew

WbsedclNew('all', '', '', 1, '', '')

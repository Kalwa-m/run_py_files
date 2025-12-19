import os
import sys

sys.path.append("/home/ubuntu/RPAEBBillingApi")
import time

from rpaebbills.ebbillfiles.hpseb_new import HpsebNew

HpsebNew('all', '', '', 1, '', '')

import os
import sys

sys.path.append("/home/ubuntu/RPAEBBillingApi")
import time

from rpaebbills.ebbillfiles.Tangedco_new import TangedcoNew

TangedcoNew('all', '', '', 1, '', '')

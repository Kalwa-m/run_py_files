import os
import sys

sys.path.append("/home/ubuntu/RPAEBBillingApi")
import time

from rpaebbills.ebbillfiles.Haryana_uhbvn_new import UhbvnNew

UhbvnNew('all', '', '', 1, '', '')

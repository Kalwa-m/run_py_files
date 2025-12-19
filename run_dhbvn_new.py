import os
import sys

sys.path.append("/home/ubuntu/RPAEBBillingApi")
import time

from rpaebbills.ebbillfiles.dhbvn_new import DhbvnNew

DhbvnNew('all', '', '', 1, '', '')

import os
import sys

sys.path.append("/home/ubuntu/RPAEBBillingApi")
import time

from rpaebbills.ebbillfiles.punjab_new import PunjabNew

PunjabNew('all', '', '', 1, '', '')

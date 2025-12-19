import os
import sys

sys.path.append("/home/ubuntu/RPAEBBillingApi")
import time

from rpaebbills.ebbillfiles.sbpdcl_new import SbpdclNew

SbpdclNew('all', '', '', 1, '', '')

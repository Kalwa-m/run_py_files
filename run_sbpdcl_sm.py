import os
import sys

sys.path.append("/home/ubuntu/RPAEBBillingApi")
import time

from rpaebbills.ebbillfiles.sbpdcl_sm import SbpdclNewSM

SbpdclNewSM('all', '', '', 1, '', '')

import os
import sys

sys.path.append("/home/ubuntu/RPAEBBillingApi")
import time

from rpaebbills.ebbillfiles.nbpdcl_sm import NbpdclNewSM

NbpdclNewSM('all', '', '', 1, '', '')

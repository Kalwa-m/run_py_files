import os
import sys

sys.path.append("/home/ubuntu/RPAEBBillingApi")
import time

from rpaebbills.ebbillfiles.ap_tgspdcl import Tgspdcl

Tgspdcl('all', '', '', 1, '', '')

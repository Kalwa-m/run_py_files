import os
import sys

sys.path.append("/home/ubuntu/RPAEBBillingApi")
import time

from rpaebbills.ebbillfiles.kseb_new import KerelaNew

KerelaNew('all', '', '', 1, '', '')

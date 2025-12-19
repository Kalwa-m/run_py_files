import os
import sys

sys.path.append("/home/ubuntu/RPAEBBillingApi")
import time

from rpaebbills.ebbillfiles.hescom_urban import HescomUrban

HescomUrban('all', '', '', 1, '', '')

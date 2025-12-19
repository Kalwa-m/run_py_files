import os
import sys

sys.path.append("/home/ubuntu/RPAEBBillingApi")
import time

from rpaebbills.ebbillfiles.bescom_urban import BescomUrban

BescomUrban('all', '', '', 1, '', '')

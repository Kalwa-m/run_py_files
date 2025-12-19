import os
import sys

sys.path.append("/home/ubuntu/RPAEBBillingApi")
import time

from rpaebbills.ebbillfiles.gescom_urban import GescomUrban

GescomUrban('all', '', '', 1, '', '')

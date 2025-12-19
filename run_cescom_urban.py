import os
import sys

sys.path.append("/home/ubuntu/RPAEBBillingApi")
import time

from rpaebbills.ebbillfiles.cescom_urban import CescomUrban

CescomUrban('all', '', '', 1, '', '')

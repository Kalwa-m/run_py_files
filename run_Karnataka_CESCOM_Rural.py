import os
import sys

sys.path.append("/home/ubuntu/RPAEBBillingApi")
import time

from rpaebbills.ebbillfiles.Karnataka_CESCOM_Rural import CescomruralNew

CescomruralNew('all', '', '', 1, '', '')

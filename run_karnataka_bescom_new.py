import os
import sys

sys.path.append("/home/ubuntu/RPAEBBillingApi")
import time

from rpaebbills.ebbillfiles.karnataka_bescom_new import BescomNew

BescomNew('all', '', '', 1, '', '')

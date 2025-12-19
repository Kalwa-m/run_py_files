import os
import sys

sys.path.append("/home/ubuntu/RPAEBBillingApi")
import time

from rpaebbills.ebbillfiles.gj_mgvcl_new import MgvclNew

MgvclNew('all', '', '', 1, '', '')

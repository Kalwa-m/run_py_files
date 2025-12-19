import os
import sys

sys.path.append("/home/ubuntu/RPAEBBillingApi")
import time

from rpaebbills.ebbillfiles.gujrat_pgvcl_new import GjpgvclNew

GjpgvclNew('all', '', '', 1, '', '')

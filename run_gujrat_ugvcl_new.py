import os
import sys

sys.path.append("/home/ubuntu/RPAEBBillingApi")
import time

from rpaebbills.ebbillfiles.gujrat_ugvcl_new import GjugvclNew

GjugvclNew('all', '', '', 1, '', '')

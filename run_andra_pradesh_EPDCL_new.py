import os
import sys

sys.path.append("/home/ubuntu/RPAEBBillingApi")
import time

from rpaebbills.ebbillfiles.andra_pradesh_EPDCL_new import ApepdclNew

ApepdclNew('all', '', '', 1, '', '')

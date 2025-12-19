import os
import sys

sys.path.append("/home/ubuntu/RPAEBBillingApi")
import time

from rpaebbills.ebbillfiles.ap_apspdcl_new import ApspdclNew

ApspdclNew('all', '', '', 1, '', '')

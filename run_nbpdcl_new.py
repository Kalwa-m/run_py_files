import os
import sys

sys.path.append("/home/ubuntu/RPAEBBillingApi")
import time

from rpaebbills.ebbillfiles.nbpdcl_new import NbpdclNew

NbpdclNew('all', '', '', 1, '', '')

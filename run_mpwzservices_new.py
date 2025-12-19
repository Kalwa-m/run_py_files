import os
import sys

sys.path.append("/home/ubuntu/RPAEBBillingApi")
import time

from rpaebbills.ebbillfiles.mpwzservices_new import MpwzNew

MpwzNew('all', '', '', 1, '', '')

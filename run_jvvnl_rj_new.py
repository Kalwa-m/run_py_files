import os
import sys

sys.path.append("/home/ubuntu/RPAEBBillingApi")
import time

from rpaebbills.ebbillfiles.jvvnl_rj_new import JvvnlNew

JvvnlNew('all', '', '', 1, '', '')

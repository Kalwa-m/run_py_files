import os
import sys

sys.path.append("/home/ubuntu/RPAEBBillingApi")
import time

from rpaebbills.ebbillfiles.Jdvnl_new import Jdvnl

Jdvnl('all', '', '', 1, '', '')

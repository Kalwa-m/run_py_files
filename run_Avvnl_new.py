import os
import sys

sys.path.append("/home/ubuntu/RPAEBBillingApi")
import time

from rpaebbills.ebbillfiles.Avvnl_new import Avvnl

Avvnl('all', '', '', 1, '', '')

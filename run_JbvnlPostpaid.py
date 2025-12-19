import os
import sys

sys.path.append("/home/ubuntu/RPAEBBillingApi")
import time

from rpaebbills.ebbillfiles.JbvnlPostpaid import JbvnlPostpaid

JbvnlPostpaid('all', '', '', 1, '', '')

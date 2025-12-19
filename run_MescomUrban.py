import os
import sys

sys.path.append("/home/ubuntu/RPAEBBillingApi")
import time

from rpaebbills.ebbillfiles.MescomUrban import MescomRural

MescomRural('all', '', '', 1, '', '')

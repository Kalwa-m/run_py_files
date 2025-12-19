import os
import sys

sys.path.append("/home/ubuntu/RPAEBBillingApi")
import time

from rpaebbills.ebbillfiles.MescomRural import MescomUrban

MescomUrban('all', '', '', 1, '', '')

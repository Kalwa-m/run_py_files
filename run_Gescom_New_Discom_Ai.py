import os
import sys

sys.path.append("/home/ubuntu/RPAEBBillingApi")
import time

from rpaebbills.ebbillfiles.Gescom_New_Discom_Ai import GescomNewDiscomAi

GescomNewDiscomAi('all', '', '', 1, '', '')
